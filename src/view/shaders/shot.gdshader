// Weapon beams, tracers and shock rings: a white-hot center that falls off
// to the weapon color at the silhouette. One shared material; color and fade
// are per instance because GeometryInstance3D.transparency is ignored by the
// Mobile renderer, so shots used to vanish instead of fading.
shader_type spatial;
render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled, fog_disabled;

instance uniform vec4 hue : source_color = vec4(1.0);
instance uniform float strength = 1.0;
instance uniform float heat = 0.0;  // 0 soft haze, 1 white-hot core.

void fragment() {
	float facing = clamp(dot(normalize(NORMAL), normalize(VIEW)), 0.0, 1.0);
	ALBEDO = mix(hue.rgb, vec3(1.0), heat * smoothstep(0.35, 0.95, facing)) * mix(1.0, 1.4, heat);
	ALPHA = clamp(hue.a * strength * mix(facing, 1.0, heat), 0.0, 1.0);
}
