# Owlbear: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 3 |
| Statblocks | MM /monster/303, XMM /monster/333 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft, climb 40 ft |

## Appearance

Canon: 5e/5.5e.

- Bear body under a shaggy coat of bristly fur and feathers, yellowish brown to brownish black; feathers dominate around the head. `[owlbear.lore.01]`
- Owl head with big round red-rimmed eyes and a hooked or serrated beak in yellow to dull ivory; heavy talon-like claws. `[owlbear.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.owlbear.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_beak | attack | required | action:Beak |
| attack_claws | attack | required | action:Claws |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Fights with claws and beak: grabs prey, crushes it in a bear hug and tears at it with the beak; screeches when wounded. `[owlbear.lore.04]`
- Extremely aggressive, attacks almost anything that moves; poor tree climber because of its weight. `[owlbear.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
