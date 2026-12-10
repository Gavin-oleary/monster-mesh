# Gibbering Mouther: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / M / 2 |
| Statblocks | MM /monster/185, XMM /monster/200 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 150 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 75.0 cm (space 5 ft) |
| Movement | walk 20 ft, swim 20 ft |

## Appearance

Canon: 5e/5.5e.

- Large blob made entirely of mouths and eyes; with them closed it looks like a lump of earth. `[gibbering-mouther.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.gibbering_mouther.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_swim | move | required | swim |
| attack_bites | attack | required | action:Bites |
| attack_blinding_spittle | attack | required | action:Blinding Spittle |
| attack_bite | attack | required | action:Bite |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Babbles constantly, maddening those who hear it. `[gibbering-mouther.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
