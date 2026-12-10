# Beholder: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / L / 13 |
| Statblocks | MM /monster/51, XMM /monster/60 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 122.0 cm (space 10 ft) |
| Movement | walk 5 ft, fly 40 ft, hover 40 ft |

## Appearance

Canon: 5e/5.5e.

- Floating spherical body with one large central eye and ten smaller eyes on stalks. `[beholder.lore.01]`
- A huge gaping maw full of teeth beneath the central eye. `[beholder.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.beholder.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_bite | attack | required | action:Bite |
| attack_eye_rays | attack | required | action:Eye Rays |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Xenophobic, greedy and quick to attack; fires magical rays from its eyestalks, central eye projects an anti-magic cone. `[beholder.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
