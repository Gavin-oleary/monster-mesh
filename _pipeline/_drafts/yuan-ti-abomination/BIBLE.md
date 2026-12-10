# Yuan-ti Abomination: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 7 |
| Statblocks | MM /monster/444, XMM /monster/497 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 450 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e.

- Towering yuan-ti with a snake head, scaled humanoid arms and a massive serpent lower body. `[yuan-ti-abomination.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.yuan_ti_abomination.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| attack_constrict | attack | required | action:Constrict |
| attack_scimitar | attack | required | action:Scimitar (Abomination Form Only) |
| attack_longbow | attack | required | action:Longbow (Abomination Form Only) |
| attack_poison_spray | attack | required | action:Poison Spray |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- The purest and most powerful of the yuan-ti castes; rules temples. `[yuan-ti-abomination.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
