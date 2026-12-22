shader_type spatial;
render_mode blend_mix, depth_draw_opaque, cull_back;

uniform vec4 paint_primary : source_color = vec4(0.35, 0.45, 0.45, 1.0);
uniform vec4 paint_secondary : source_color = vec4(0.75, 0.70, 0.55, 1.0);
uniform vec4 badge_ink : source_color = vec4(0.97, 0.92, 0.78, 1.0);
uniform vec4 team_mark : source_color = vec4(0.9, 0.25, 0.25, 1.0);
uniform int paint_pattern = 1;
uniform int badge_shape = 4;
uniform float lamp_glow = 0.8;

const float PLATE = 0.17;            // World size of one tone step.
const float STRIPE_MIN_SPAN = 0.42;  // Narrower parts stay in the primary color.

// Per-part instance parameters: dozens of articulated parts can use one
// cached material while their markings stay aligned with their own armor.
instance uniform vec3 paint_origin = vec3(0.0);
instance uniform vec3 panel_min = vec3(0.0);
instance uniform vec3 panel_span = vec3(1.0);
instance uniform float badge_enabled = 0.0;

varying vec3 paint_pos;
varying vec3 paint_normal;

void vertex() {
	paint_pos = VERTEX + paint_origin;
	paint_normal = NORMAL;
}

void fragment() {
	// Recipes store sRGB hex; Mobile lights in linear space.
	vec3 authored = OUTPUT_IS_SRGB ? COLOR.rgb : pow(COLOR.rgb, vec3(2.2));
	vec3 span = max(panel_span, vec3(0.01));
	vec3 rel = (paint_pos - panel_min) / span;
	// Cheap stand-in for ambient occlusion: every part darkens toward its
	// lower edge, so stacked plates, arms and legs read as separate masses.
	float shade = mix(0.62, 1.0, smoothstep(0.0, 0.45, rel.y));
	// Slight tone steps between plates; follows the part, never the camera.
	vec3 plate = floor(paint_pos / PLATE + paint_normal * 0.01);
	shade *= 0.93 + 0.12 * fract(sin(dot(plate, vec3(12.99, 78.23, 37.72))) * 43758.5);
	ALBEDO = authored * shade;
	ROUGHNESS = 0.72;
	METALLIC = 0.15;
	// Cockpit glass, eyes and sensor lights are the only strongly colored
	// unpainted cells; let them glow so the face of the 'Mech reads at night.
	float tone = max(authored.r, max(authored.g, authored.b)) - min(authored.r, min(authored.g, authored.b));
	EMISSION = authored * smoothstep(0.12, 0.35, tone) * (1.0 - step(0.5, UV2.x)) * lamp_glow;
	// UV2.x is the armor/structure role from the mesher. Weapons, joints,
	// exposed internals and scorched cavities keep their authored colors.
	if (UV2.x > 0.5) {
	float accent = 0.0;
	if (paint_pattern == 1) { // broad diagonal sash
		accent = 1.0 - step(0.16, abs(rel.y - (0.21 + 0.62 * rel.x)));
	} else if (paint_pattern == 2) { // paired horizontal unit stripes
		accent = 1.0 - step(0.07, min(abs(rel.y - 0.33), abs(rel.y - 0.41)));
	} else if (paint_pattern == 3) { // split panel
		accent = step(0.59, rel.x);
	} else if (paint_pattern == 4) { // large-scale irregular camouflage
		vec2 block = floor(paint_pos.xz * 6.0 + paint_pos.y * 2.0);
		accent = step(0.56, fract(sin(dot(block, vec2(12.7, 78.2))) * 43758.5));
	}
	// Stripes belong on broad plates. On barrels, shins and fingers the same
	// band repeated per part turned the whole 'Mech into tiger stripes.
	accent *= step(STRIPE_MIN_SPAN, min(max(span.x, span.z), span.y));
	float source_value = clamp(dot(COLOR.rgb, vec3(0.30, 0.59, 0.11)) * 1.65, 0.57, 1.05);
	vec3 armor = mix(authored, paint_primary.rgb * source_value, 0.87);
	armor = mix(armor, paint_secondary.rgb * source_value, accent * 0.86);

	// Recessed-on-surface geometric field badge, front of the main torso
	// plates only. No projector, polygon, decal plane or floating geometry.
	if (badge_enabled > 0.5 && paint_normal.z < -0.9 &&
			paint_pos.z < panel_min.z + max(0.07, panel_span.z * 0.28)) {
		vec2 glyph = (rel.xy - vec2(0.5, 0.64)) * vec2(2.2, 2.6);
		float radius = length(glyph);
		if (radius < 0.58) {
			armor = mix(armor, paint_secondary.rgb * 0.64, 0.92);
			float ink = 0.0;
			if (badge_shape == 1) { // three claw cuts
				float slash = glyph.x + glyph.y * 0.39;
				ink = 1.0 - step(0.065, min(abs(slash + 0.28), min(abs(slash), abs(slash - 0.28))));
			} else if (badge_shape == 2) { // spread wings
				ink = 1.0 - step(0.12, abs(abs(glyph.y) - (0.43 - abs(glyph.x) * 0.7)));
			} else if (badge_shape == 3) { // sun / starburst
				float rays = abs(sin(atan(glyph.y, glyph.x) * 4.0));
				ink = 1.0 - step(0.12, radius);
				ink = max(ink, step(0.9, rays) * (1.0 - step(0.48, radius)));
			} else if (badge_shape == 4) { // diamond
				ink = 1.0 - step(0.10, abs(abs(glyph.x) + abs(glyph.y) - 0.47));
			} else if (badge_shape == 5) { // spear / pennant
				ink = 1.0 - step(0.10, abs(abs(glyph.x) - (0.48 - glyph.y) * 0.45));
				ink *= step(-0.42, glyph.y) * (1.0 - step(0.42, glyph.y));
			} else { // cross
				ink = max(1.0 - step(0.105, abs(glyph.x)), 1.0 - step(0.105, abs(glyph.y)));
			}
			armor = mix(armor, badge_ink.rgb, ink * 0.97);
		}
	}
	// Thin red/blue identification flash distinguishes opposing teams even
	// when they field the same faction; it stays on the main torso plating.
	if (badge_enabled > 0.5 && paint_normal.z < -0.9 &&
			rel.y > 0.13 && rel.y < 0.19 && rel.x > 0.17 && rel.x < 0.83) {
		armor = mix(armor, team_mark.rgb, 0.88);
	}
	ALBEDO = armor * shade;
	}
}
