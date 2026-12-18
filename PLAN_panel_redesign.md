# Plan: Buildings-style Nations panel

Status: phase 1 (layout) done and tested in game; phase 2 (Nations filters) done and tested in game; phase 3 (All Tags options) done and tested in game; phase 4 (search) dropped: it cannot work (see Phase 4); phase 5 (docs) done. The redesign is complete. This file is a `.md`, so `deploy.ps1`
leaves it out of the release.

## Goal

Replace the three tabs (Nations, Empires, All Tags) with two pages laid out like vanilla's Buildings panel:

- **Nations page** (the panel's first page): a search bar (dropped, see Phase 4), a **Filters** section that opens and closes, four sort
  columns, the scrolling list of rows (unchanged), and at the bottom a **View all tags** button.
- **All Tags page**: the same layout, but an **Options** section instead of Filters. Options don't hide rows: they
  change how the nation is placed (or overwritten). A back arrow in the header returns to the Nations page, and the
  bottom button reads **View nations**.
- **Empires** is removed. Power blocs come back later as their own work (they will replace Empires), not in this plan.

Every filter and option is a row of round icon buttons like the Buildings panel's lines (an "All" grid icon first,
where there is one). The names below are internal names and tooltip hints; each tooltip says plainly what the button
does.

## Page layouts

### Nations page

| Line | Buttons |
|---|---|
| Status | All · Recognised · Unrecognised |
| Rank | All · Great Power · Major Power · Minor Power · Insignificant Power (vanilla's unrecognised ranks merged into the matching rank) |
| Period | All · Ancient & Medieval (before ~1650) · Early Modern (~1650-1835) · Post-1836 · Fictional |
| Subject | All · Independent · Protectorate · Puppet · Colonial · Personal union |
| Availability | All · Available · Tag in use |
| Checkbox | Overwrite tag? (today's tag override mode) |

Nations are always placed on their whole land, with their own laws: there is no single-province choice here (the user's
choice). For one province, use the tag on the All Tags page.

Subject groups for the filter: Protectorate = protectorate, dominion, tributary; Puppet = puppet, vassal, crown land;
Colonial = colony, chartered company; Personal union = personal union. Today's entries use colony 16, puppet 9,
protectorate 5, crown land 4, chartered company 4, personal union 4, dominion 1, vassal 1.

### All Tags page

| Line | Buttons |
|---|---|
| Status | Original · Recognised · Unrecognised |
| Territory | Original (releasable land) · 1836 · Capital state · Capital province |
| Government | Original · Monarchy · Democratic republic · Presidential dictatorship · Council republic · Anarchist · Fascist · Theocracy |
| Subject | Independent · Protectorate · Puppet · Personal union |
| Checkbox | Overwrite tag? |

- **Territory 1836** hides the tags that held no land in 1836.
- **The mod's own tags** (`NEW_TAGS`) are in the All Tags list (done: their land is in `_tools/anp_releasable.txt`,
  combined with v3-all-tags-releasable's). None has 1836 land, so Territory 1836 hides them all.
- **Government** law sets (all exist in 1.15; the rest of each set comes from the tag's Original laws):
  - Monarchy: `law_monarchy`
  - Democratic republic: `law_parliamentary_republic`, `law_universal_suffrage`
  - Presidential dictatorship: `law_presidential_republic`, `law_autocracy`
  - Council republic: `law_council_republic`
  - Anarchist: `law_anarchy`
  - Fascist: `law_single_party_state`, `law_ethnostate`
  - Theocracy: `law_theocracy`
  The generator checks each set's cross-group needs (`check_laws`) and adds its technology with prerequisites, as now.
- **Subject**: the overlord is the country being played or observed. Protectorate and puppet are vanilla's two
  autonomy levels (2 and 1). Under an unrecognised overlord the event uses vanilla's equivalents instead: tributary for
  protectorate, vassal for puppet (`valid_overlord_country_types`). Colony, dominion and chartered company are left
  out: their subject must be a colonial or company country, which clashes with the Status option.

### Shared

- Sort columns, like the Buildings panel's column headers: **Name · Tag · Culture · Region** (strategic region of the
  capital, then name). Each column toggles ascending and descending, as the sort buttons do now. Region replaces the
  category dropdown. No group headers (script lists can't hold them).
- Each row's state count and tooltip: Nations rows show their whole land; All Tags rows follow the Territory option.
- Rows, tooltips, flags, "Tag in use", the observer message and the "Load nations" / "Load all tags" buttons stay as
  they are.

## How it works

### Filters rebuild the list in script

Hidden rows in a `fixedgridbox` leave gaps, so filters can't just hide rows in the GUI. Instead:

1. A filter button stores its value in a global variable (`anp_f_status`, `anp_f_rank`, `anp_f_period`,
   `anp_f_subject`, `anp_f_avail`), then rebuilds the list. The current sort is a global variable too (`anp_sort`).
2. The rebuild is one event per sort order (as today), in which the generator writes, for each entry in that order,
   `if = { limit = { <its precomputed filter checks> } add_to_global_variable_list = ... }`. The checks are written
   from each entry's known values, so there is one event per order, not one per combination.
3. Players click through scripted GUIs; observers through the console (`event anp_filter.N`). Setting variables and
   rebuilding a list moves nothing on the map, so these run straight in the console with no relay.
4. Availability goes stale as nations are placed, so every placing event rebuilds the Nations list at its end.

Consequence: filters and sort are global, so in multiplayer everyone shares them and they are kept in the save. Sorting
already works this way.

### Options are read when the nation is placed

Today each placement variant is its own set of events (`LAND_EVENTS`: whole land and `_opm`). With the options that
would be 3 x 4 x 8 x 4 = 384 variants for each of 734 tags, so instead:

1. An option button stores its value in a global variable (`anp_o_status`, `anp_o_territory`, `anp_o_gov`,
   `anp_o_subject`), through a scripted GUI for players and `event anp_option.N` in the console for observers.
2. Each tag keeps **one** placing event and **one** override event. Inside, the generator writes branches:
   `if = { limit = { global_var:anp_o_territory = flag:capital_state } set_owner_of_provinces = { ... } }`, and the
   same for status (country type and that kind's technology), government (laws plus their technology) and subject.
3. The `_opm` events, scripted GUIs and console commands are removed from both pages: Capital province is the
   Territory option on All Tags, and Nations entries are always placed whole.
4. Each row's state count and tooltip pick the loc key for the chosen territory (`anp_pn_<id>_states_<territory>`,
   `_tt_<territory>`), replacing today's `_full`/`_opm` pair.
5. The overwrite checkbox stays a per-player GUI variable, as it only decides which event the row runs.

Rules the generator applies (tell me if any is wrong):

- A decentralised tag stays decentralised only with Status, Government and Subject all on Original/Independent. Any
  other choice places it as unrecognised, since vanilla's subject types don't accept decentralised countries and their
  laws are the traditional set. The tooltip says so.
- (All Tags only: Nations entries have fixed laws, so their names are exact.) The row's name is the one the game
  shows with the Original government. With another government the game may rename
  the nation (a republican HRE, for example); the tooltip warns of this. Working out every tag's name under every
  government is left for later.

### Search (dropped: see Phase 4)

The data types dump has `PdxGuiEditboxGetText`, so the typed text can be read, likely as
`ontextedited = "[GetVariableSystem.Set('anp_q', PdxGuiEditboxGetText(PdxGuiWidget.AccessSelf))]"`. There is no
substring or lower-case function, only `EqualTo_string`. So the plan is:

- The generator writes a loc key for every prefix of every word of each row's name and tag, in lower case and
  capitalised (`anp_m_<ID>_fra`, `anp_m_<ID>_Fra`). A row matches when `Localize` of its key for the query is not the
  key itself (a missing key comes back as the key).
- Rows hidden this way leave gaps in a `fixedgridbox`, so search needs the list in a `dynamicgridbox`. That's fine for
  the Nations list (about 100 rows); for All Tags (734) it needs a speed test.

Search only filters what's on screen (GUI side), so it is per player.

## Phases

Each phase ends with a regenerate, a diff and report check, and an in-game test by you.

### Phase 1: Layout (done)

- The section's checkboxes are in place: Overwrite tag on both pages, and Place as single province on All Tags until
  phase 3 replaces it. Nations rows no longer have a single-province land.

- Remove the tab bar (`TABS`, `tab_visible`) and the Empires tab (`empty_tab`).
- Header like the Buildings panel: title, back arrow on the All Tags page.
- Page switch: GUI variable `anp_page_all`; bottom button "View all tags" / "View nations".
- Sort columns Name, Tag, Culture, Region; add culture to the Nations sorts and region to both.
- Remove the category dropdown (`CATEGORIES`, `cat_dropdown`, `cat_list`, `cat_button`, `anp_pn_cat`).
- The search bar and the Filters/Options section are drawn but empty, so the layout can be checked in game.
- Reuse vanilla's `building_browser_filter_line` and `_button` types if they can be used from our GUI file; else copy
  them under `anp_` names. The generator asserts they still exist after a patch.

### Added after phase 1 (done)

- Both pages' row tooltips show the capital's strategic region under the capital, the one the Region sort uses
  (the user's request).

### Phase 2: Nations filters (done, tested in game)

Built as below, with these choices: filter values are numbers in global variables (`anp_f_<filter>`; 0 or unset is
All), each sort order's fill is a scripted effect, and the current order is the global variable `anp_pn_order`. A
period goes by the subtitle's last year, as the theme does (the first year made "Empire of the 130 departments, 1812"
medieval). Icons: status `lens_toolbar_icons/offer_recognition` and `ask_for_recognition`; rank `flag/power_rank_04`
(great) to `_01`; period `generic_icons/levels1-3` and `cultural_fervor` (fictional); subject `lens_toolbar_icons/
guarantee_independence`, `protectorate`, `puppet`, `colony`, `personal_union` (the 30-pixel diplomatic action icons
were too small); availability `generic_icons/green_checkmark` and `map_list_lock`.


- `nations.py`: a `"period"` key where the subtitle has no year and the entry isn't fantasy; the generator asserts
  every entry gets a period.
- Generator: each entry's filter values; the filter variables; the rebuild events with per-entry checks; the filter
  buttons with icons and tooltips; the selected button shown with vanilla's selection ring.
- Placing events rebuild the Nations list at their end.
- Icons to try first (vanilla): `flag/power_rank_01-04.dds` for ranks; `icons/diplomatic_action_icons/protectorate_15`,
  `puppet_15`, `personal_union_15`, `dominion_15` for subjects; `offer_recognition` / `request_recognition` for status.
  Period and availability need picking.

### Phase 3: All Tags options (done, tested in game)

Built as planned, with these choices:

- **Fascist** is the corporate state with a single-party state and ethnostate: vanilla's fascist flags need the
  corporate state (`coa_fascist_trigger`). **Anarchist** is the council republic with anarchy and cooperative
  ownership, as anarchy needs cooperative ownership and that needs a council republic.
- A tag's own law that a government leaves without a law it needs is replaced by its group's `LAW_FALLBACK`
  (Subjecthood by National Supremacy, an elder council by Autocracy); every tag under every government is
  checked when generating.
- Each tag has a setup effect (`anp_setup_<tag>`), run by its placing and override events, built from shared
  effects (each status's technology, each government's laws, the subject pact), so the events stay one per tag.
- **Capital state** is the whole of the tag's capital state, whoever holds it.
- Icons: Original uses the filters' All icon; Territory uses the clock (1836), the state icon (capital state) and
  the establish-colony icon (capital province); Government the law icons; Status and Subject as on the Nations page.
- The Government and Status notes (renaming, decentralised tags) are in the option buttons' tooltips, not each
  row's.
- **Observers:** the console fires the relay with no target, then on each fallback tag. Only the first relay to run
  now queues its event (a two-day global variable, cleared when the event runs), so the overlord is the observed
  country and an override is applied once. To test: observing, place a tag as a protectorate.
- **Observers only while paused:** the first test crashed the game when Trucial States was placed while it ran (the
  console racing the game's update). Every observer button (rows, filters, options, sorts, Load) is now greyed out
  while the game runs, with a tooltip saying to pause.


- Generator: options as global variables; one placing and one override event per tag with option branches; remove
  `LAND_EVENTS`' `_opm` set and its scripted GUIs, console commands and loc.
- Territory: compute each tag's 1836 land (start-date owners from `common/history/states`) and capital-state land;
  write the four loc keys per row; Territory 1836 rebuilds All Tags without tags with no 1836 land.
- Government: the law sets above, with technology, checked when generating.
- Subject: overlord pact made straight after `set_country_type`, as now; the tributary/vassal swap under an
  unrecognised overlord.
- Report: each tag's four territories (states and provinces).
- Icons: `icons/law_icons/monarchy`, `parliamentary_republic`, `presidential_republic`, `council_republic`,
  `anarchy`, `single_party_state`, `theocracy`; subject icons as in phase 2. Status and territory need picking.

### Phase 4: Search (dropped, as it cannot work in 1.15)

Built and tried in game over four rounds, then dropped with the search bar itself (the user's choice over leaving a
bar that does nothing). What the tests showed:

- `PdxGuiEditboxGetText` returns a `CUTF8String`. A property can display it (a tooltip with
  `[PdxGuiEditboxGetText(PdxGuiWidget.FindChild('...'))]` showed the typed text), but nothing else takes it:
  `EqualTo_string` on it failed every frame ("FetchData failed" in `error.log`), and `GetVariableSystem.Set` with it,
  with `.GetString` or with `Concatenate('x', ...)` stored nothing, though the same `onclick` stored a fixed string.
- The editbox's `ontextedited` fires, but `PdxGuiEditboxGetText` gives nothing there, whichever widget it names.
- So no row can be matched against what is typed. Only a function that turns a `CUTF8String` into a `CString`,
  should a later data types dump show one, would make the prefix-key plan above work.

### Phase 5: Docs (done)

- CLAUDE.md's design rules were kept up to date phase by phase; phase 5 cleared what was left of the old panel
  (the All Tags tab, the Nations page's region categories and the Place as OPM checkbox in `nations.py`'s comments
  and the generator's header) and moved the fantasy nations list to the potential nations rule.

## In-game tests that decide details

1. **Overlord when observing**: the console's no-target event should run on the observed country, so it becomes the
   overlord. The console also fires the event on `CONSOLE_FALLBACK_TAGS`; check Britain never becomes the overlord.
   Fallback if it does: the row's console command also runs an event that names the observed country, built from a
   per-tag number in custom localization.
2. **Reading an option in the GUI**: is `EqualTo_string(GetGlobalVariable('anp_o_gov').GetFlagName, 'monarchy')`
   usable for the selected ring? Fallback: one existence variable per option value.
3. **Decentralised tags** given other laws or a subject: confirm the "becomes unrecognised" rule behaves.
4. **Search**: settled, it cannot work (see Phase 4).
5. **Multiplayer**: filters and options are shared by all players (accepted, like sorting).
