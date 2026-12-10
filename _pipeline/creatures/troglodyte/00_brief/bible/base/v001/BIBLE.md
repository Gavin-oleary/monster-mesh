# Troglodyte: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | humanoid / M / 1/4 |
| Statblocks | MM /monster/394, XMM /monster/442 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 168 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 84.0 cm (space 5 ft) |
| Movement | walk 30 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e.

- Reptilian humanoid like a pale cave lizard: lizard head, spindly but muscular arms, squat legs, long slender tail, rough leathery scales. `[troglodyte.lore.01]`
- Grey-brown skin that can shift colour like a chameleon; males have a frill from brow to neck; small black eyes; visible claws and fangs. `[troglodyte.lore.02]`
- 5.5e: resembles a pale cave lizard and can change scale colour to blend in. `[troglodyte.lore.03]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.troglodyte.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Ambush hunter: climbs cavern walls or bursts from fissures; gives off a nauseating stench, stronger when angry or afraid. `[troglodyte.lore.05]`
- Throws javelins then closes with stone axes, claws and teeth; avoids light and fire. `[troglodyte.lore.06]`

## Open conflicts

- creature type

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
