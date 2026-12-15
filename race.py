"""Maze Rush: run with python3 race.py. Uses only the standard library."""
import json
import webbrowser
from math import isqrt
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ALGORITHMS = ['BFS', 'DFS', 'Dijkstra', 'A*']


def solve(grid, algorithm):
    """Return the expansion order and the route, using flat cell indices."""
    n = isqrt(len(grid))
    start, goal = n + 1, len(grid) - n - 2
    frontier = [start]
    parent = {start: None}
    cost = {start: 0}
    visited = set()
    order = []
    weighted = algorithm in ('Dijkstra', 'A*')

    def priority(cell):
        row, col = divmod(cell, n)
        distance = abs(n - 2 - row) + abs(n - 2 - col)
        return cost[cell] + (distance if algorithm == 'A*' else 0)

    while frontier:
        # Stable sorting keeps the same tie order as the offline version.
        if weighted:
            frontier.sort(key=priority)
        cell = frontier.pop() if algorithm == 'DFS' else frontier.pop(0)
        visited.add(cell)
        order.append(cell)
        if cell == goal:
            path = []
            while cell is not None:
                path.append(cell)
                cell = parent[cell]
            return {'path': path[::-1], 'order': order}

        for neighbor in (cell - n, cell + 1, cell + n, cell - 1):
            if not grid[neighbor] or neighbor in visited:
                continue
            candidate = cost[cell] + grid[neighbor]
            if neighbor not in cost:
                frontier.append(neighbor)
            elif not weighted or candidate >= cost[neighbor]:
                continue
            cost[neighbor] = candidate
            parent[neighbor] = cell
    return None


class Handler(BaseHTTPRequestHandler):
    def reply(self, data, mime):
        self.send_response(200)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == '/':
            self.reply(Path(__file__).with_name('MazeRush.html').read_bytes(), 'text/html; charset=utf-8')
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != '/solve':
            return self.send_error(404)
        try:
            length = int(self.headers.get('Content-Length', 0))
            if not 0 < length <= 5000:
                raise ValueError
            grid = json.loads(self.rfile.read(length))
            if not isinstance(grid, list) or len(grid) not in (169, 441, 961):
                raise ValueError
            n = isqrt(len(grid))
            for i, value in enumerate(grid):
                if type(value) != int or value not in (0, 1, 3, 6):
                    raise ValueError
                if value and (i % n in (0, n-1) or i // n in (0, n-1)):
                    raise ValueError
            if grid[n+1] != 1 or grid[-n-2] != 1:
                raise ValueError
        except (ValueError, RecursionError):
            return self.send_error(400)
        results = {name: solve(grid, name) for name in ALGORITHMS}
        self.reply(json.dumps(results).encode(), 'application/json')


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 0), Handler) as server:
        url = 'http://127.0.0.1:' + str(server.server_port)
        print('Open', url, '• Ctrl+C to stop', flush=True)
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
