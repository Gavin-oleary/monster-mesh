# Frost Giant: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | giant / H / 8 |
| Statblocks | MM /monster/149, XMM /monster/161 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 640 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 320.0 cm (space 15 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Huge true giant with skin and hair in shades of blue and white; long beards often crusted with frost. `[frost-giant.lore.01]`
- Wears furs and crude iron armour and horned helms; carries greataxes or battleaxes. `[frost-giant.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.frost_giant.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_greataxe | attack | required | action:Greataxe |
| attack_rock | attack | required | action:Rock |
| attack_frost_axe | attack | required | action:Frost Axe |
| attack_great_bow | attack | required | action:Great Bow |
| attack_war_cry | attack | required | bonus:War Cry |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Ambushes from snowy heights, hurls boulders first, then closes in with axes; values strength and battle prowess. `[frost-giant.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
