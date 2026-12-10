# Monodrone: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / M / 1/8 |
| Statblocks | MM /monster/277 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 91 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 45.5 cm (space 5 ft) |
| Movement | walk 30 ft, fly 30 ft |

## Appearance

Canon: 5e/5.5e.

- Simple spherical construct with one eye, two mechanical arms, two legs and small working wings. `[monodrone.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.monodrone.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_dagger | attack | required | action:Dagger |
| attack_javelin | attack | required | action:Javelin |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Barely intelligent; can do one task at a time and obeys the modron hierarchy absolutely. `[monodrone.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
