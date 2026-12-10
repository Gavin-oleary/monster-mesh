# Froghemoth: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / H / 10 |
| Statblocks | MPMM /monster/101, VGM /monster/53 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 400 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 200.0 cm (space 15 ft) |
| Movement | walk 30 ft, swim 30 ft |

## Appearance

Canon: 5e/5.5e.

- Huge frog-like amphibian with four tentacles, a long tongue, and three eyes on a retractable stalk. `[froghemoth.lore.01]`
- Yellow belly shading to light green sides and a mottled green back and tentacles. `[froghemoth.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.froghemoth.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_swim | move | required | swim |
| attack_bite | attack | required | action:Bite |
| attack_tentacle | attack | required | action:Tentacle |
| attack_tongue | attack | required | action:Tongue |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Bullywug tribes lure froghemoths to their dens and pay them tribute in food. `[froghemoth.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
