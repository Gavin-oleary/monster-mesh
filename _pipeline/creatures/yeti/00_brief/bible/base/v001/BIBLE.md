# Yeti: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 3 |
| Statblocks | MM /monster/430, XMM /monster/484 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 122.0 cm (space 10 ft) |
| Movement | walk 40 ft, climb 40 ft |

## Appearance

Canon: 5e/5.5e.

- Upright cross between a human and a bear, with heavy white fur that turns brown in short northern summers. `[yeti.lore.01]`
- Extra translucent eyelid lets it see through snowstorms; big clawed hands. `[yeti.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.yeti.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_claw | attack | required | action:Claw |
| attack_chilling_gaze | attack | required | action:Chilling Gaze |
| attack_ice_throw | attack | required | action:Ice Throw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Ambushes from snow or long grass; fights with claws and crushing grip; its gaze can freeze a startled victim. `[yeti.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
