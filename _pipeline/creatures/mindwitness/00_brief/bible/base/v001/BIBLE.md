# Mindwitness: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / L / 5 |
| Statblocks | MPMM /monster/156, VGM /monster/83 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 183 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 0 ft, fly 20 ft, hover 20 ft |

## Appearance

Canon: 5e/5.5e.

- Beholder-like orb with a large central eye and ten eyestalks on top. `[mindwitness.lore.01]`
- Lamprey-like mouth ringed by four large octopus-like tentacles. `[mindwitness.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.mindwitness.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_bite | attack | required | action:Bite |
| attack_tentacles | attack | required | action:Tentacles |
| attack_eye_ray | attack | required | action:Eye Ray |
| attack_eye_rays | attack | required | action:Eye Rays |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- A beholder transformed by mind flayers into a telepathic relay. `[mindwitness.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
