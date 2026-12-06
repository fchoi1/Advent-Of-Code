package main

import (
	"bufio"
	"flag"
	"fmt"
	"math"
	"os"
	"strconv"
	"strings"
)

type Machine struct {
	lights  string
	config  [][]int
	joltage []int
}

type Factory struct {
	useTest  bool
	machines []Machine
}

func parseInts(s string) []int {
	parts := strings.Split(s[1:len(s)-1], ",")
	nums := make([]int, len(parts))
	for i, p := range parts {
		nums[i], _ = strconv.Atoi(p)
	}
	return nums
}

func (this *Factory) getInput() {
	inputFile := "input.txt"
	if this.useTest {
		inputFile = "input-test.txt"
	}

	file, _ := os.Open(inputFile)
	defer file.Close()
	scanner := bufio.NewScanner(file)

	for scanner.Scan() {
		items := strings.Fields(scanner.Text())
		if len(items) == 0 {
			continue
		}

		var config [][]int
		for _, raw := range items[1 : len(items)-1] {
			config = append(config, parseInts(raw))
		}

		this.machines = append(this.machines, Machine{
			lights:  items[0][1 : len(items[0])-1],
			config:  config,
			joltage: parseInts(items[len(items)-1]),
		})
	}
}

func toggle(currString string, config []int) string {
	b := []byte(currString)
	for _, i := range config {
		if b[i] == '.' {
			b[i] = '#'
		} else {
			b[i] = '.'
		}
	}
	return string(b)
}

func countButtons(desired string, config [][]int) int {

	visited := make(map[string]bool)
	N := len(desired)
	start := strings.Repeat(".", N)

	queue := []string{start}
	depth := 0

	for len(queue) > 0 {
		var temp []string
		for _, curr := range queue {
			if visited[curr] {
				continue
			}
			visited[curr] = true

			if curr == desired {
				return depth
			}
			for _, c := range config {
				temp = append(temp, toggle(curr, c))
			}
		}
		depth += 1
		queue = temp
	}
	return -1
}

func (this *Factory) getPart1() int {

	ans := 0
	for _, row := range this.machines {
		desired := row.lights
		config := row.config
		ans += countButtons(desired, config)
	}

	return ans
}

// Requires linear algebra (RREF); non-intuitive without a constraint solver like Z3.
func solveMachinePart2(m Machine) int {
	numCounters := len(m.joltage)
	numButtons := len(m.config)

	// Build augmented matrix [A | b]
	mat := make([][]float64, numCounters)
	for i := range mat {
		mat[i] = make([]float64, numButtons+1)
		mat[i][numButtons] = float64(m.joltage[i])
	}
	for btnIdx, counters := range m.config {
		for _, cIdx := range counters {
			mat[cIdx][btnIdx] = 1
		}
	}

	// Gaussian elimination to Reduced Row Echelon Form (RREF)
	pivotCol := make([]int, 0, numCounters)
	isPivot := make([]bool, numButtons)
	row := 0

	for col := 0; col < numButtons && row < numCounters; col++ {
		best := row
		for r := row + 1; r < numCounters; r++ {
			if math.Abs(mat[r][col]) > math.Abs(mat[best][col]) {
				best = r
			}
		}
		if math.Abs(mat[best][col]) < 1e-9 {
			continue // Free variable column
		}

		mat[row], mat[best] = mat[best], mat[row]
		div := mat[row][col]
		for c := col; c <= numButtons; c++ {
			mat[row][c] /= div
		}
		for r := 0; r < numCounters; r++ {
			if r != row && math.Abs(mat[r][col]) > 1e-9 {
				factor := mat[r][col]
				for c := col; c <= numButtons; c++ {
					mat[r][c] -= factor * mat[row][c]
				}
			}
		}

		pivotCol = append(pivotCol, col)
		isPivot[col] = true
		row++
	}

	// Identify free variables and their safe upper bounds
	var freeCols []int
	var maxFree []int
	for col := 0; col < numButtons; col++ {
		if !isPivot[col] {
			freeCols = append(freeCols, col)
			bound := math.MaxInt
			for _, cIdx := range m.config[col] {
				bound = min(bound, m.joltage[cIdx])
			}
			if bound == math.MaxInt {
				bound = 0
			}
			maxFree = append(maxFree, bound)
		}
	}

	// DFS over free variables to minimize total button presses
	bestTotal := math.MaxInt
	freeVals := make([]int, len(freeCols))

	var search func(idx int, currentFreeSum int)
	search = func(idx int, currentFreeSum int) {
		if currentFreeSum >= bestTotal {
			return
		}
		if idx == len(freeCols) {
			total := currentFreeSum
			for r := range pivotCol {
				val := mat[r][numButtons]
				for fIdx, fCol := range freeCols {
					val -= mat[r][fCol] * float64(freeVals[fIdx])
				}
				rounded := math.Round(val)
				if rounded < 0 || math.Abs(val-rounded) > 1e-7 {
					return
				}
				total += int(rounded)
			}
			bestTotal = min(bestTotal, total)
			return
		}

		for v := 0; v <= maxFree[idx]; v++ {
			freeVals[idx] = v
			search(idx+1, currentFreeSum+v)
		}
	}

	search(0, 0)
	if bestTotal == math.MaxInt {
		return 0
	}
	return bestTotal
}

// Requires linear algebra (RREF); non-intuitive without a constraint solver like Z3.
func (this *Factory) getPart2() int {
	ans := 0
	for _, row := range this.machines {
		ans += solveMachinePart2(row)
	}

	return ans
}

func main() {
	useTest := flag.Bool("test", false, "use test input file")
	flag.Parse()

	factory := &Factory{
		useTest: *useTest,
	}
	factory.getInput()
	fmt.Println("Day 10 part 1:", factory.getPart1())
	fmt.Println("Day 10 part 2:", factory.getPart2())
}
