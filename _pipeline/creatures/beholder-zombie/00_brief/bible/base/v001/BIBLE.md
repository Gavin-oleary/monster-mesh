# Beholder Zombie: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | undead / L / 5 |
| Statblocks | MM /monster/52, XMM /monster/61 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 183 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 5 ft, fly 20 ft, hover 20 ft |

## Appearance

Canon: 5e/5.5e.

- Decayed, rotting beholder corpse that barely resembles its living form. `[beholder-zombie.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.beholder_zombie.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_bite | attack | required | action:Bite |
| attack_eye_ray | attack | required | action:Eye Ray |
| attack_eye_rays | attack | required | action:Eye Rays |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Still hovers, but many of its eye rays no longer work. `[beholder-zombie.lore.02]`
- Mindless servant of whoever animated it. `[beholder-zombie.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
