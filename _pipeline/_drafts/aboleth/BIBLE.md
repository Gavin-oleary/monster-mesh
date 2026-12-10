# Aboleth: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / L / 10 |
| Statblocks | MM /monster/1, XMM /monster/3 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 610 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 10 ft, swim 40 ft |

## Appearance

Canon: 5e/5.5e.

- Huge fish-like amphibian, sea-green above and orange-pink below, with three stacked eyes on a triangular head. `[aboleth.lore.01]`
- Four long tentacles behind the head and shorter tendrils under it; coated in grey mucus. `[aboleth.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.aboleth.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_swim | move | required | swim |
| attack_tentacle | attack | required | action:Tentacle |
| attack_tail | attack | required | action:Tail |
| attack_enslave | attack | required | action:Enslave (3/Day) |
| attack_consume_memories | attack | required | action:Consume Memories |
| attack_dominate_mind | attack | required | action:Dominate Mind (2/Day) |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Enslaves minds telepathically; lashes with tentacles whose slime transforms skin. `[aboleth.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
