# Brown Bear: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | beast / L / 1 |
| Statblocks | MM /monster/67, XMM /monster/78 |
| Body plan family | quadruped |
| Route | K |
| Render path | classic_lod |
| Primary measure | length = 274 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e (real-world brown bear).

- Large brown-furred bear; grizzlies are a bigger, more aggressive variety of the same animal. `[brown-bear.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.brown_bear.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| attack_claws | attack | required | action:Claws |
| attack_claw | attack | required | action:Claw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Territorial and dangerous omnivore, more so when challenged. `[brown-bear.lore.03]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07, PD-10
