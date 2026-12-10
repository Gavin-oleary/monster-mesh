# Gorgon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 5 |
| Statblocks | MM /monster/199, XMM /monster/219 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 300 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Large bull covered in dusky metallic scales. `[gorgon.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.gorgon.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_gore | attack | required | action:Gore |
| attack_hooves | attack | required | action:Hooves |
| attack_petrifying_breath | attack | required | action:Petrifying Breath |
| attack_trample | attack | required | bonus:Trample |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Animal intelligence; attacks intruders on sight and cannot be domesticated. `[gorgon.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
