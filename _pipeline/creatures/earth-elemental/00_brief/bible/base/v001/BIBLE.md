# Earth Elemental: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | elemental / L / 5 |
| Statblocks | MM /monster/124, XMM /monster/138 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 366 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 183.0 cm (space 10 ft) |
| Movement | walk 30 ft, burrow 30 ft |

## Appearance

Canon: 5e/5.5e.

- Plods like a walking hill; vaguely humanoid with club-like arms of jagged stone and a head of dirt and stone. `[earth-elemental.lore.01]`
- Bodies set with chunks of metal, gems, crystals, striations or living plants; each is distinct. `[earth-elemental.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.earth_elemental.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| attack_slam | attack | required | action:Slam |
| attack_rock_launch | attack | required | action:Rock Launch |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Glides through unworked earth and stone like liquid; tremorsense pinpoints foes on the ground. `[earth-elemental.lore.04]`
- Slams foes with brute strength; a living siege weapon against stone and earth. `[earth-elemental.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07, PD-05
