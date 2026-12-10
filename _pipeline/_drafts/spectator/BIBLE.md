# Spectator: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / M / 3 |
| Statblocks | MM /monster/363, XMM /monster/404 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 122 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 61.0 cm (space 5 ft) |
| Movement | walk 5 ft, fly 30 ft, hover 30 ft |

## Appearance

Canon: 5e/5.5e.

- Floating spherical body with one large central eye, a toothed mouth and four eyestalks. `[spectator.lore.01]`
- Lesser beholder kin; mottled brown and purple hide. `[spectator.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.spectator.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_bite | attack | required | action:Bite |
| attack_eye_rays | attack | required | action:Eye Rays |
| attack_spell_reflection | attack | required | reaction:Spell Reflection |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Summoned to guard a treasure for up to a century; uses eye rays and reflects spells. `[spectator.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
