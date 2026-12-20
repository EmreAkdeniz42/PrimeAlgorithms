# PrimeAlgorithms

**An ongoing project exploring, implementing, and comparing different prime number algorithms.**

PrimeAlgorithms is a Python project focused on prime number generation and primality testing.

The main goal is to build a collection of different algorithms over time, understand how they work, and compare their performance under different conditions.

Rather than focusing only on execution time, this project aims to evaluate algorithms using multiple criteria, including speed, memory usage, and correctness.

## Project Motivation

This project started as a video idea for my YouTube channel. I wanted to explore different approaches to finding prime numbers, understand their working principles, and compare their performance.

What started as a video idea has grown into a longer-term project where I plan to implement more algorithms, experiment with optimizations, and build a consistent benchmarking environment.

## Implemented Algorithms

| Algorithm | Description | Status |
|---|---|---|
| Trial Division | Checks possible divisors to identify prime numbers. | Implemented |
| Sieve of Eratosthenes | Finds all prime numbers up to a given limit by eliminating multiples. | Implemented |

More algorithms and optimized versions will be added over time.

## Performance Evaluation

Each algorithm will be evaluated using a common benchmarking approach.

The main evaluation criteria are:

- **Execution Time:** How long does the algorithm take to complete?
- **Memory Usage:** How much memory does it require during execution?
- **Correctness:** Does it produce the correct results?
- **Scalability:** How does its performance change as the input size increases?
- **Accuracy:** Does the algorithm always provide an exact result, or can it produce probabilistic results?

The goal is to understand not only which algorithm is faster, but also the trade-offs between different approaches.

Benchmark results and visual comparisons will be stored in the `results/` directory.

## Project Structure

```text
PrimeAlgorithms/
│
├── src/
│   ├── main.py
│   ├── benchmark.py
│   ├── plotting.py
│   └── ...
│
├── results/
│   └── ...
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Requirements

- Python 3
- Dependencies listed in `requirements.txt`

### Installation

Clone the repository:

```bash
git clone https://github.com/EmreAkdeniz42/PrimeAlgorithms.git
cd PrimeAlgorithms
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Running the Project

Run the main script:

```bash
python src/main.py
```

Run performance benchmarks:

```bash
python src/benchmark.py
```

Generate performance plots:

```bash
python src/plotting.py
```

*Note: These commands assume the corresponding scripts are named as shown. Update them if the filenames or entry points change.*

## Future Plans

This project is continuously evolving. Planned improvements include:

- [ ] Implement more prime number algorithms.
- [ ] Explore optimized versions of existing algorithms.
- [ ] Compare algorithms across different input sizes.
- [ ] Improve memory usage measurements.
- [ ] Add automated correctness tests.
- [ ] Introduce repeated benchmarks and statistical analysis.
- [ ] Generate more detailed performance visualizations.
- [ ] Compare deterministic and probabilistic primality tests.
- [ ] Explore parallel and multi-threaded implementations.
- [ ] Document the mathematical foundations and complexity of each algorithm.

## YouTube Video

This project was originally inspired by a video I created for my YouTube channel, where I introduced and explained two different prime number algorithms.

[**Watch the video on YouTube**](https://youtu.be/zuT-4ng2XnE?si=254FWXCGW7B_EfLn)

## Contributing

This is a personal learning and exploration project. New algorithms, optimization ideas, benchmarking methods, and improvements are always welcome.

## License

This project is licensed under the [MIT License](LICENSE).