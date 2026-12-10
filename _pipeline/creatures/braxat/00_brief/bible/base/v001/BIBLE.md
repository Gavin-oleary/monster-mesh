# Braxat: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | giant / H / 9 |
| Statblocks | BAM /monster/14 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 305 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 152.5 cm (space 15 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Huge armour-plated humanoid giant with spiked hide and a reptilian tail. `[braxat.lore.01]`
- The reference shows it wielding a spiked club. `[braxat.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.braxat.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_greatclub | attack | required | action:Greatclub |
| attack_acid_breath | attack | required | action:Acid Breath |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Psionic predator that breathes a cloud of poison. `[braxat.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
