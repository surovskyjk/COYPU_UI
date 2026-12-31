## The main parts of the interface as Godot 4 controls. Run it from the root of this repository:
##   godot --path examples/godot -s parts.gd -- light blue
##   godot --path examples/godot -s parts.gd -- dark blue /full/path/picture.png    saves a picture and ends
extends SceneTree

const SIGN_COLOURS := {&"outdated": &"ink", &"accepted": &"ink_soft", &"done": &"accent", &"running": &"accent", &"waiting": &"line_strong"}
var root_dir := ProjectSettings.globalize_path("res://").path_join("../..").simplify_path()
var tokens: GDScript
var c: Dictionary


func _init() -> void:
	var asked := OS.get_cmdline_user_args()
	var theme_name := StringName(asked[0] if asked.size() > 0 else "light")
	var accent := StringName(asked[1] if asked.size() > 1 else "blue")
	# In an app write CoypuTokens in place of tokens: the class has a global name there.
	tokens = load(root_dir.path_join("dist/coypu_tokens.gd"))
	c = tokens.colours(theme_name, accent)
	root.theme = tokens.theme(theme_name, accent, font("Regular"), font("SemiBold"))
	root.title = "COYPU, části rozhraní"
	RenderingServer.set_default_clear_color(c[&"surface"])
	await process_frame
	root.size = Vector2i(1040, 540)
	build()
	if asked.size() > 2:
		root.size *= 2
		root.content_scale_factor = 2.0
		for i in 6:
			await process_frame
		await RenderingServer.frame_post_draw
		root.get_texture().get_image().save_png(asked[2])
		quit()


func font(style: String) -> FontFile:
	var f := FontFile.new()
	f.load_dynamic_font(root_dir.path_join("fonts/IBMPlexSans-%s.ttf" % style))
	return f


## An icon is drawn white and coloured by the theme, so it follows the text of its button. currentColor means nothing in Godot.
func icon(path: String, size: int) -> ImageTexture:
	var source := FileAccess.get_file_as_string(root_dir.path_join("icons/%s.svg" % path)).replace("currentColor", "#FFFFFF")
	var picture := Image.new()
	picture.load_svg_from_string(source, 3.0 * size / (16 if path.begins_with("signs/") else 24))
	picture.generate_mipmaps()
	var texture := ImageTexture.create_from_image(picture)
	texture.set_size_override(Vector2i(size, size))
	return texture


func sign_of(kind: StringName) -> TextureRect:
	var r := TextureRect.new()
	r.texture = icon("signs/%s" % kind, 16)
	r.modulate = c[SIGN_COLOURS.get(kind, kind)]
	r.stretch_mode = TextureRect.STRETCH_KEEP
	r.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	r.size_flags_vertical = Control.SIZE_SHRINK_BEGIN
	return r


func label(text: String, look: StringName = &"") -> Label:
	var l := Label.new()
	l.text = text
	l.theme_type_variation = look
	return l


func button(text: String, look: StringName = &"", picture := "", off := false, why := "") -> Button:
	var b := Button.new()
	b.text = text
	b.theme_type_variation = look
	b.disabled = off
	b.tooltip_text = why
	b.custom_minimum_size.y = tokens.CONTROL_NORMAL
	if picture:
		b.icon = icon(picture, tokens.CONTROL_ICON)
	if look == &"Tool" or (look == &"Primary" and picture):
		b.icon_alignment = HORIZONTAL_ALIGNMENT_CENTER
		b.vertical_icon_alignment = VERTICAL_ALIGNMENT_TOP
	return b


func field(name: String, value: String, unit: String, look: StringName, note := "", can_type := true, sign_kind: StringName = &"") -> Control:
	var edit := LineEdit.new()
	edit.text = value
	edit.theme_type_variation = look
	edit.alignment = HORIZONTAL_ALIGNMENT_RIGHT
	edit.editable = can_type
	edit.custom_minimum_size = Vector2(104, tokens.CONTROL_NORMAL)
	var under := [label(note, &"Note")]
	if sign_kind:
		under.push_front(sign_of(sign_kind))
	return column([label(name), row([edit, label(unit, &"Note")]), row(under)], 4)


func message(look: StringName, kind: StringName, title: String, text: String) -> Control:
	var p := PanelContainer.new()
	p.theme_type_variation = look
	p.add_child(row([sign_of(kind), column([label(title, &"Note" if kind == &"outdated" else &"Title"), label(text)], 2)]))
	return p


func row(parts: Array, gap := 8) -> HBoxContainer:
	return fill(HBoxContainer.new(), parts, gap)


func column(parts: Array, gap := 8) -> VBoxContainer:
	return fill(VBoxContainer.new(), parts, gap)


func fill(box: BoxContainer, parts: Array, gap: int) -> BoxContainer:
	box.add_theme_constant_override(&"separation", gap)
	for p: Control in parts:
		box.add_child(p)
	return box


func build() -> void:
	var tabs := TabBar.new()
	for t in ["Trasa", "Stavby", "Terén", "Vlak"]:
		tabs.add_tab(t)
	root.canvas_item_default_texture_filter = Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	var on := button("Přichytávat", &"Tool", "select")
	on.toggle_mode = true
	on.button_pressed = true
	var ribbon := row([button("Vložit nástupiště", &"Primary", "platform"), button("Výhybka…", &"Tool", "turnout"), on,
			button("Export…", &"Tool", "export", true, "Nejdřív opravte 1 chybu.")], 4)

	var focused := button("Klávesnicí")
	var buttons := row([button("Použít změnu", &"Primary"), button("Zrušit"), focused, button("Smazat", &"", "", true, "Prvek používá jízda Os.")])
	var fields := row([field("Délka", "140", "m", &"Number"), field("Sklon", "1,8", "‰", &"Warning", "Nad 1 ‰.", true, &"warning"),
			field("Šířka", "−3", "m", &"Error", "Zadejte kladnou šířku.", true, &"error")], 24)
	var results := row([field("Nedostatek", "105", "z 150 mm", &"Number", "Výpočet.", false),
			field("Nedostatek", "134", "z 150 mm", &"Outdated", "Neaktuální, změnil se poloměr.", false, &"outdated")], 24)

	var ticks := row([], 24)
	for t in [["Přichytit ke kolejím", true, false], ["Stíny", false, false], ["Trolejové vedení", true, true]]:
		var tick := CheckBox.new()
		tick.text = t[0]
		tick.button_pressed = t[1]
		tick.disabled = t[2]
		ticks.add_child(tick)

	var tree := Tree.new()
	tree.hide_root = true
	tree.custom_minimum_size = Vector2(300, 150)
	var top := tree.create_item()
	for group in [["Koleje", "Kolej 1", "Kolej 2, návrh"], ["Stavby", "Nástupiště 1"]]:
		var parent := tree.create_item(top)
		parent.set_text(0, group[0])
		for child: String in group.slice(1):
			var item := tree.create_item(parent)
			item.set_text(0, child)
			if child == "Nástupiště 1":
				item.select(0)

	var states := column([], 6)
	for s in [[&"done", "Hotovo"], [&"ok", "Uloženo"], [&"warning", "Ke kontrole"], [&"accepted", "Přijato s důvodem"], [&"outdated", "Neaktuální"], [&"running", "Probíhá"], [&"error", "Chyba"], [&"waiting", "Čeká"]]:
		states.add_child(row([sign_of(s[0]), label(s[1])]))

	var left := column([label("Karty a pás příkazů", &"Title"), tabs, ribbon, label("Tlačítka", &"Title"), buttons, ticks, label("Pole", &"Title"), fields, results], 14)
	var right := column([label("Zprávy", &"Title"), message(&"MessageWarning", &"warning", "Sklon nástupiště 1,8 ‰", "Nad 1 ‰. Zapíše se do reportu."),
			message(&"MessageError", &"error", "Model se neuložil", "Disk D: je plný. Změny jsou jen v paměti."),
			message(&"MessageOutdated", &"outdated", "Objem 1 240 m³", "Neaktuální. Změnil se terén."),
			label("Vrstvy a stavy", &"Title"), row([tree, states], 24)], 12)
	var page := MarginContainer.new()
	for side in [&"margin_left", &"margin_right", &"margin_top", &"margin_bottom"]:
		page.add_theme_constant_override(side, 28)
	page.set_anchors_preset(Control.PRESET_FULL_RECT)
	page.add_child(row([left, right], 48))
	root.add_child(page)
	focused.grab_focus.call_deferred()
