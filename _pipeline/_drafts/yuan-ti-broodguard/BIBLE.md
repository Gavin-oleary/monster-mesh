# Yuan-ti Broodguard: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / M / 2 |
| Statblocks | MPMM /monster/254, VGM /monster/137 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Emaciated scaled humanoid with no hair, small bloodshot eyes, a flicking forked tongue and black claws. `[yuan-ti-broodguard.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.yuan_ti_broodguard.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_claws | attack | required | action:Claws |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Mindless guardian created from a captive by yuan-ti ritual. `[yuan-ti-broodguard.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
