# Glabrezu: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 9 |
| Statblocks | MM /monster/190, XMM /monster/207 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 457 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 228.5 cm (space 10 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Broad, muscular demon with two pairs of arms: big pincer arms and small clawed hands from the stomach. `[glabrezu.lore.01]`
- Canine head with goat horns and a fanged muzzle; wrinkled russet-to-black skin; purple eyes. `[glabrezu.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.glabrezu.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_pincer | attack | required | action:Pincer |
| attack_fist | attack | required | action:Fist |
| attack_pummel | attack | required | action:Pummel |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Cunning tempter that grants wishes to corrupt mortals. `[glabrezu.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
