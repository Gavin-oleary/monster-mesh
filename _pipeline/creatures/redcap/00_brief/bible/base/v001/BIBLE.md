# Redcap: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fey / S / 3 |
| Statblocks | MPMM /monster/185, VGM /monster/101 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 91 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 45.5 cm (space 5 ft) |
| Movement | walk 25 ft |

## Appearance

Canon: 5e/5.5e.

- Wizened, hunch-backed little man with leathery skin and a grin of sharp protruding teeth. `[redcap.lore.01]`
- Wears heavy iron boots and a pointed red cap kept soaked in blood; carries a sickle-like blade in the reference. `[redcap.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.redcap.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_wicked_sickle | attack | required | action:Wicked Sickle |
| attack_ironbound_pursuit | attack | required | action:Ironbound Pursuit |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Murderous; charges head-on, its iron boots making it loud and clumsy except in the rush to kill. `[redcap.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
