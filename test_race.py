import unittest
from race import solve, ALGORITHMS


class MazeTests(unittest.TestCase):
    def test_demo(self):
        rows = ['11166666111','10100000001','10101111001','10001001001',
                '11111001001','00000001001','11111111001','10000000001',
                '11111111101','00100000101','11100000111']
        grid = [0]*169
        for y, row in enumerate(rows,1):
            for x, value in enumerate(row,1):
                grid[y*13+x] = int(value)
        for name in ALGORITHMS:
            result = solve(grid, name)
            path = result['path']
            self.assertEqual((path[0],path[-1]), (14,154))
            self.assertTrue(all(abs(a-b) in (1,13) for a,b in zip(path,path[1:])))
            self.assertEqual(len(set(result['order'])),len(result['order']))
            cost = sum(grid[i] for i in path[1:])
            print(name, len(path)-1, cost)
            if name == 'BFS':
                self.assertEqual(len(path)-1,20)
            if name in ('A*','Dijkstra'):
                self.assertLess(cost,45)

    def test_blocked(self):
        grid = [0]*169
        grid[14] = grid[154] = 1
        for name in ALGORITHMS:
            self.assertIsNone(solve(grid,name))


if __name__ == '__main__':
    unittest.main()
