
## A Theme for the controls of Godot 4, for example in the first scene:
##   get_tree().root.theme = CoypuTokens.theme(&"light", &"blue", load("res://fonts/IBMPlexSans-Regular.ttf"), load("res://fonts/IBMPlexSans-SemiBold.ttf"))
## The look of one control is chosen by its theme_type_variation. The names are in docs/handoff.md, examples/godot/parts.gd shows them.
static func theme(name: StringName = &"light", accent: StringName = &"blue", text: Font = null, strong: Font = null) -> Theme:
	var c := colours(name, accent)
	var t := Theme.new()
	var none := StyleBoxEmpty.new()
	t.default_font = text
	t.default_font_size = SIZE_TEXT

	for kind in [&"Button", &"OptionButton", &"MenuButton"]:
		_button(t, kind, c, c[&"surface"], c[&"line_strong"], c[&"ink"])
	_button(t, &"Primary", c, c[&"fill"], c[&"fill"], c[&"on_fill"], &"Button")
	for state in [&"hover", &"pressed", &"hover_pressed"]:
		t.set_stylebox(state, &"Primary", box(c[&"fill"].darkened(0.14 if state == &"hover" else 0.28), c[&"fill"], 1, 12, 5))
	t.set_font(&"font", &"Primary", strong)
	_button(t, &"Tool", c, Color.TRANSPARENT, Color.TRANSPARENT, c[&"ink"], &"Button")

	for kind in [&"CheckBox", &"CheckButton"]:
		for state in [&"normal", &"hover", &"pressed", &"hover_pressed", &"disabled"]:
			t.set_stylebox(state, kind, none)
		_text(t, kind, c, c[&"ink"])
		t.set_stylebox(&"focus", kind, frame(c[&"accent"]))
	for on in [true, false]:
		for off in [true, false]:
			var ground: Color = c[&"ink_off"] if on and off else c[&"fill"] if on else c[&"surface"]
			var edge: Color = c[&"ink_off"] if off else c[&"fill"] if on else c[&"line_strong"]
			var tick := '<path d="M4.5 9.5l3 3 6-7" fill="none" stroke="#%s" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>' % ON_FILL.to_html(false)
			var picture := '<rect x="1" y="1" width="16" height="16" rx="2" fill="#%s" stroke="#%s"/>' % [ground.to_html(false), edge.to_html(false)]
			t.set_icon(("checked" if on else "unchecked") + ("_disabled" if off else ""), &"CheckBox", drawing(picture + (tick if on else ""), 18))

	_field(t, &"LineEdit", c, c[&"surface"], c[&"line_strong"], 1)
	t.set_stylebox(&"read_only", &"LineEdit", box(c[&"sunken"], c[&"sunken"], 1, 9, 5))
	_field(t, &"Warning", c, c[&"warning_soft"], c[&"warning"], 2, &"LineEdit")
	_field(t, &"Error", c, c[&"error_soft"], c[&"error"], 2, &"LineEdit")
	t.set_type_variation(&"Outdated", &"LineEdit")
	var old := DashedBox.new(c[&"surface"], c[&"line_strong"])
	t.set_stylebox(&"normal", &"Outdated", old)
	t.set_stylebox(&"read_only", &"Outdated", old)
	t.set_color(&"font_uneditable_color", &"Outdated", c[&"ink_soft"])
	t.set_type_variation(&"Number", &"LineEdit")
	for kind in [&"Number", &"Warning", &"Error"]:
		t.set_font(&"font", kind, strong)

	t.set_color(&"font_color", &"Label", c[&"ink"])
	for kind: StringName in [&"Note", &"Value", &"Title"]:
		t.set_type_variation(kind, &"Label")
	t.set_color(&"font_color", &"Note", c[&"ink_soft"])
	t.set_font_size(&"font_size", &"Note", SIZE_NOTE)
	t.set_font(&"font", &"Value", strong)
	t.set_font_size(&"font_size", &"Value", SIZE_VALUE)
	t.set_font(&"font", &"Title", strong)
	t.set_font_size(&"font_size", &"Title", SIZE_TITLE)

	for kind in [&"Panel", &"PanelContainer"]:
		t.set_stylebox(&"panel", kind, box(c[&"surface"], c[&"line"], 1, 12, 9))
	for kind: StringName in [&"News", &"MessageWarning", &"MessageError", &"MessageOk", &"MessageOutdated"]:
		t.set_type_variation(kind, &"PanelContainer")
	t.set_stylebox(&"panel", &"News", box(c[&"surface"], c[&"line_strong"], 1, 12, 9))
	t.set_stylebox(&"panel", &"MessageWarning", box(c[&"warning_soft"], c[&"warning"], 1, 12, 9))
	t.set_stylebox(&"panel", &"MessageError", box(c[&"error_soft"], c[&"error"], 1, 12, 9))
	t.set_stylebox(&"panel", &"MessageOk", box(c[&"ok_soft"], c[&"ok"], 1, 12, 9))
	t.set_stylebox(&"panel", &"MessageOutdated", DashedBox.new(c[&"surface"], c[&"line_strong"], 12, 9))

	for kind in [&"TabBar", &"TabContainer"]:
		var chosen := box(Color.TRANSPARENT, c[&"accent"], 0, 12, 9)
		chosen.border_width_bottom = 3
		chosen.set_corner_radius_all(0)
		var other := box(Color.TRANSPARENT, Color.TRANSPARENT, 0, 12, 9)
		other.border_width_bottom = 3
		t.set_stylebox(&"tab_selected", kind, chosen)
		for state in [&"tab_unselected", &"tab_hovered", &"tab_disabled"]:
			t.set_stylebox(state, kind, other)
		t.set_stylebox(&"tab_focus", kind, frame(c[&"accent"]))
		t.set_color(&"font_selected_color", kind, c[&"ink"])
		t.set_color(&"font_hovered_color", kind, c[&"ink"])
		t.set_color(&"font_unselected_color", kind, c[&"ink_soft"])
		t.set_color(&"font_disabled_color", kind, c[&"ink_off"])
	t.set_stylebox(&"panel", &"TabContainer", box(c[&"surface"], c[&"line"], 1, 12, 9))

	for kind in [&"Tree", &"ItemList"]:
		t.set_stylebox(&"panel", kind, box(c[&"surface"], c[&"line"], 1, 4, 4))
		for state in [&"selected", &"selected_focus", &"hovered_selected", &"hovered_selected_focus"]:
			t.set_stylebox(state, kind, box(c[&"soft"], c[&"soft"], 0, 4, 2))
		t.set_stylebox(&"hovered", kind, box(c[&"hover"], c[&"hover"], 0, 4, 2))
		t.set_stylebox(&"focus", kind, frame(c[&"accent"]))
		for state in [&"font_color", &"font_hovered_color", &"font_selected_color", &"font_hovered_selected_color"]:
			t.set_color(state, kind, c[&"ink"])
		t.set_color(&"font_disabled_color", kind, c[&"ink_soft"])
		t.set_color(&"guide_color", kind, Color.TRANSPARENT)
	var arrow := '<path d="%s" fill="none" stroke="#%s" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/>'
	var grey: String = c[&"ink_soft"].to_html(false)
	t.set_icon(&"arrow", &"Tree", drawing(arrow % ["M4 6l4 4 4-4", grey], 16))
	t.set_icon(&"arrow_collapsed", &"Tree", drawing(arrow % ["M6 4l4 4-4 4", grey], 16))
	t.set_icon(&"arrow", &"OptionButton", drawing(arrow % ["M4 6l4 4 4-4", grey], 16))

	t.set_stylebox(&"panel", &"PopupMenu", box(c[&"surface"], c[&"line_strong"], 1, 4, 4))
	t.set_stylebox(&"hover", &"PopupMenu", box(c[&"soft"], c[&"soft"], 0, 4, 2))
	t.set_color(&"font_color", &"PopupMenu", c[&"ink"])
	t.set_color(&"font_hover_color", &"PopupMenu", c[&"ink"])
	for state in [&"font_accelerator_color", &"font_disabled_color", &"font_separator_color"]:
		t.set_color(state, &"PopupMenu", c[&"ink_soft"])
	t.set_stylebox(&"panel", &"TooltipPanel", box(c[&"ink"], c[&"ink"], 0, 11, 7))
	t.set_color(&"font_color", &"TooltipLabel", c[&"surface"])

	t.set_stylebox(&"background", &"ProgressBar", box(c[&"surface"], c[&"line_strong"], 1, 0, 0))
	t.set_stylebox(&"fill", &"ProgressBar", box(c[&"accent"], c[&"accent"], 0, 0, 0))
	t.set_stylebox(&"slider", &"HSlider", box(c[&"line_strong"], c[&"line_strong"], 0, 0, 2))
	for state in [&"grabber_area", &"grabber_area_highlight"]:
		t.set_stylebox(state, &"HSlider", box(c[&"accent"], c[&"accent"], 0, 0, 2))
	for kind in [&"HSeparator", &"VSeparator"]:
		var line := StyleBoxLine.new()
		line.color = c[&"line"]
		line.vertical = kind == &"VSeparator"
		t.set_stylebox(&"separator", kind, line)
	return t


static func box(ground: Color, edge: Color, width: int, across: int, down: int) -> StyleBoxFlat:
	var b := StyleBoxFlat.new()
	b.bg_color = ground
	b.border_color = edge
	b.set_border_width_all(width)
	b.set_corner_radius_all(RADIUS_CONTROL)
	b.content_margin_left = across
	b.content_margin_right = across
	b.content_margin_top = down
	b.content_margin_bottom = down
	return b


## A small drawing for the theme, sharp up to 300% scaling.
static func drawing(inside: String, size: int) -> ImageTexture:
	var picture := Image.new()
	picture.load_svg_from_string('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">%s</svg>' % [size, size, inside], 3.0)
	picture.generate_mipmaps()
	var texture := ImageTexture.create_from_image(picture)
	texture.set_size_override(Vector2i(size, size))
	return texture


## The visible focus. Godot draws it over the control, so it has no ground.
static func frame(edge: Color) -> StyleBoxFlat:
	var b := box(Color.TRANSPARENT, edge, 2, 0, 0)
	b.draw_center = false
	return b


static func _text(t: Theme, kind: StringName, c: Dictionary, ink: Color) -> void:
	for state in [&"", &"_hover", &"_pressed", &"_hover_pressed", &"_focus"]:
		t.set_color(StringName("font%s_color" % state), kind, ink)
		t.set_color(StringName("icon%s_color" % (state if state else "_normal")), kind, ink)
	t.set_color(&"font_disabled_color", kind, c[&"ink_off"])
	t.set_color(&"icon_disabled_color", kind, c[&"ink_off"])


static func _button(t: Theme, kind: StringName, c: Dictionary, ground: Color, edge: Color, ink: Color, base: StringName = &"") -> void:
	if base:
		t.set_type_variation(kind, base)
	_text(t, kind, c, ink)
	t.set_stylebox(&"normal", kind, box(ground, edge, 1, 12, 5))
	t.set_stylebox(&"hover", kind, box(c[&"hover"], edge, 1, 12, 5))
	t.set_stylebox(&"pressed", kind, box(c[&"soft"], c[&"accent"], 1, 12, 5))
	t.set_stylebox(&"hover_pressed", kind, box(c[&"soft"], c[&"accent"], 1, 12, 5))
	t.set_stylebox(&"disabled", kind, box(Color.TRANSPARENT, c[&"line"] if edge.a > 0.0 else edge, 1, 12, 5))
	t.set_stylebox(&"focus", kind, frame(c[&"ink"] if kind == &"Primary" else c[&"accent"]))


static func _field(t: Theme, kind: StringName, c: Dictionary, ground: Color, edge: Color, width: int, base: StringName = &"") -> void:
	if base:
		t.set_type_variation(kind, base)
	t.set_stylebox(&"normal", kind, box(ground, edge, width, 9, 5))
	t.set_stylebox(&"focus", kind, frame(c[&"accent"]))
	for part in [&"font_color", &"font_uneditable_color", &"caret_color"]:
		t.set_color(part, kind, c[&"ink"])
	t.set_color(&"font_placeholder_color", kind, c[&"ink_soft"])
	t.set_color(&"selection_color", kind, c[&"fill"])
	t.set_color(&"font_selected_color", kind, c[&"on_fill"])


## A dashed edge means only one thing: out of date. StyleBoxFlat cannot draw it.
class DashedBox extends StyleBox:
	var ground: Color
	var edge: Color

	func _init(ground_: Color = Color.WHITE, edge_: Color = Color.BLACK, across := 9, down := 5) -> void:
		ground = ground_
		edge = edge_
		content_margin_left = across
		content_margin_right = across
		content_margin_top = down
		content_margin_bottom = down

	func _draw(item: RID, rect: Rect2) -> void:
		RenderingServer.canvas_item_add_rect(item, rect, ground)
		var r := rect.grow(-0.5)
		var corners := [r.position, Vector2(r.end.x, r.position.y), r.end, Vector2(r.position.x, r.end.y)]
		for i in 4:
			var a: Vector2 = corners[i]
			var b: Vector2 = corners[(i + 1) % 4]
			var way := a.direction_to(b)
			var length := a.distance_to(b)
			var at := 0.0
			while at < length:
				RenderingServer.canvas_item_add_line(item, a + way * at, a + way * minf(at + 4.0, length), edge, 1.0)
				at += 7.0
