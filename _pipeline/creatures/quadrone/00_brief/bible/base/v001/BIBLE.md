# Quadrone: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / M / 1 |
| Statblocks | MM /monster/322 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 122 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 61.0 cm (space 5 ft) |
| Movement | walk 30 ft, fly 30 ft |

## Appearance

Canon: 5e/5.5e.

- Cube-shaped modron with wings, two arms and two legs; older versions have a second pair of arms instead of wings. `[quadrone.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.quadrone.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_fist | attack | required | action:Fist |
| attack_shortbow | attack | required | action:Shortbow |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Obeys the modron hierarchy absolutely; rogue quadrones are hunted down. `[quadrone.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
