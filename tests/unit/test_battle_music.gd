extends TestCase
## Regress the exact native WAV boundary involved in the Android SIGSEGV.


func test_pcm_loop_boundary_is_inside_guarded_storage() -> void:
	var count := int(BattleMusic.RATE * BattleMusic.LOOP)
	for layer in 2:
		var wav := BattleMusic._make_loop(layer)
		check_eq(wav.format, AudioStreamWAV.FORMAT_16_BITS)
		check_eq(wav.mix_rate, BattleMusic.RATE)
		check(not wav.stereo)
		check_eq(wav.loop_mode, AudioStreamWAV.LOOP_FORWARD)
		check_eq(wav.loop_begin, 0)
		check_eq(wav.loop_end, count)
		var pcm := wav.data
		check_eq(pcm.size(), (count + BattleMusic.GUARD_FRAMES) * 2)
		check(wav.loop_end * 2 + 2 <= pcm.size(), "inclusive mixer endpoint must be allocated")
		for i in BattleMusic.GUARD_FRAMES:
			check_eq(pcm.decode_s16((count + i) * 2), pcm.decode_s16(i * 2),
					"guard samples continue the loop")


func test_both_layers_mix_across_repeated_boundaries() -> void:
	# Invoke the actual native decoder/resampler, even with a dummy audio
	# device. Rate 1 at the system mix rate and an exact source-rate ratio
	# cover fractional steps and the problematic exact endpoint.
	for layer in 2:
		var wav := BattleMusic._make_loop(layer)
		for rate in [1.0, float(AudioServer.get_mix_rate()) / BattleMusic.RATE]:
			var playback := wav.instantiate_playback()
			playback.start(BattleMusic.LOOP - 0.02)
			var wraps := 0
			var previous := playback.get_playback_position()
			var nonzero := false
			var iterations := ceili(3.0 * BattleMusic.LOOP * AudioServer.get_mix_rate() / (1024.0 * rate)) + 16
			for i in iterations:
				var frames := playback.mix_audio(rate, 1024)
				if frames.size() != 1024:
					check(false, "loop stopped or returned short mix")
					break
				for frame in frames:
					if not frame.is_finite():
						check(false, "non-finite PCM output")
						break
					nonzero = nonzero or frame.length_squared() > 0.000001
				var now := playback.get_playback_position()
				if now < previous:
					wraps += 1
				previous = now
			check(wraps >= 3, "actual native loop must wrap at least three times")
			check(nonzero, "loop must produce audible samples")
			check(playback.is_playing())
			playback.stop()


func test_imported_effects_are_ogg_not_pcm() -> void:
	for key: String in BattleAudio.BANK:
		var cue := load(BattleAudio.BANK[key])
		check(cue is AudioStreamOggVorbis, key + " must stay on finite Ogg path")
