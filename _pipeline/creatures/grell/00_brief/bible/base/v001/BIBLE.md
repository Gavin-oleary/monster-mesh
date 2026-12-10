# Grell: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / M / 3 |
| Statblocks | MM /monster/206, XMM /monster/227 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 150 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 10 ft, fly 30 ft, hover 30 ft |

## Appearance

Canon: 5e/5.5e.

- Sightless floating brain with a hooked beak and a mass of tentacles. `[grell.lore.01]`
- Wrinkled damp hide from pale pink-grey to purple-pink, darker with age. `[grell.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.grell.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_tentacles | attack | required | action:Tentacles |
| attack_beak | attack | required | action:Beak |
| attack_paralyzing_tentacles | attack | required | action:Paralyzing Tentacles |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Ambush hunter from the Far Realm that floats silently above prey. `[grell.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
