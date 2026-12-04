import math
import random

print("Name: Siva Sainath Reddy Bandi")
print("USN: 1WN24CS061")
print()

DRIVER_DESTINATIONS = [(10, 12), (25, 30), (5, 8), (40, 45)]
PARKING_SPOTS = [(8, 10), (20, 28), (30, 35), (2, 7), (42, 50)]

NUM_DRIVERS = len(DRIVER_DESTINATIONS)
NUM_SPOTS = len(PARKING_SPOTS)
POPULATION_SIZE = 20
GENERATIONS = 50
MUTATION_RATE = 0.2


def calculate_distance(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


def calculate_fitness(chromosome):
    return sum(
        calculate_distance(DRIVER_DESTINATIONS[d], PARKING_SPOTS[s])
        for d, s in enumerate(chromosome)
    )


def crossover(p1, p2):
    split = random.randint(1, NUM_DRIVERS - 1)
    c1, c2 = p1[:split] + p2[split:], p2[:split] + p1[split:]

    for child in (c1, c2):
        while len(set(child)) < NUM_DRIVERS:
            missing = list(set(range(NUM_SPOTS)) - set(child))
            seen = set()
            for idx, val in enumerate(child):
                if val in seen:
                    child[idx] = missing.pop()
                seen.add(child[idx])
    return c1, c2


def mutate(chromosome):
    if random.random() < MUTATION_RATE:
        idx = random.randint(0, NUM_DRIVERS - 1)
        choices = list(set(range(NUM_SPOTS)) - set(chromosome))
        if choices:
            chromosome[idx] = random.choice(choices)
    return chromosome


population = [
    random.sample(range(NUM_SPOTS), NUM_DRIVERS) for _ in range(POPULATION_SIZE)
]

for _ in range(GENERATIONS):
    population.sort(key=calculate_fitness)
    next_gen = population[:2]

    while len(next_gen) < POPULATION_SIZE:
        p1 = min(random.sample(population, 3), key=calculate_fitness)
        p2 = min(random.sample(population, 3), key=calculate_fitness)
        c1, c2 = crossover(p1, p2)
        next_gen.extend([mutate(c1), mutate(c2)])

    population = next_gen[:POPULATION_SIZE]

final_best = min(population, key=calculate_fitness)

print("Optimized Parking Algorithm")
for driver_id, spot_id in enumerate(final_best):
    dist = calculate_distance(
        DRIVER_DESTINATIONS[driver_id], PARKING_SPOTS[spot_id]
    )
    print(f"Driver {driver_id} -> Spot {spot_id} ({dist:.2f}m)")
print(f"Total Walking Distance: {calculate_fitness(final_best):.2f}m")
