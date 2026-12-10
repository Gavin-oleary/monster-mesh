# Shambling Mound: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | plant / L / 5 |
| Statblocks | MM /monster/355, XMM /monster/396 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 122.0 cm (space 10 ft) |
| Movement | walk 30 ft, swim 20 ft |

## Appearance

Canon: 5e/5.5e.

- A moving, roughly man-shaped heap of rotting vegetation. `[shambling-mound.lore.01]`
- Reference shows a hunched mass of leaves and vines with thick vine legs. `[shambling-mound.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.shambling_mound.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_swim | move | required | swim |
| attack_slam | attack | required | action:Slam |
| attack_engulf | attack | required | action:Engulf |
| attack_charged_tendril | attack | required | action:Charged Tendril |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Slow ambusher that engulfs prey; lightning makes it stronger. `[shambling-mound.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
