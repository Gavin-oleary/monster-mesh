# Darkmantle: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / S / 1/2 |
| Statblocks | MM /monster/97, XMM /monster/114 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 91 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 45.5 cm (space 5 ft) |
| Movement | walk 10 ft, fly 30 ft |

## Appearance

Canon: 5e/5.5e.

- Squid- or octopus-like, with limestone-coloured skin and a web of skin between the tentacles. `[darkmantle.lore.01]`
- Stony dorsal shell; toothed tentacles round a lamprey-like mouth; hangs like a stalactite. `[darkmantle.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.darkmantle.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_crush | attack | required | action:Crush |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Drops from the ceiling onto prey, wraps it and creates magical darkness. `[darkmantle.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
