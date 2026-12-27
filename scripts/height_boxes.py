"""Certified log heights and positions of Farey vertices for large trees."""

from bisect import bisect_left
from collections import deque
import ctypes as ct
from dataclasses import dataclass
from fractions import Fraction
from math import log
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from marked_boxes import insert_seed, require, word
import numpy as np

HERE = Path(__file__).resolve().parent
BUILD = HERE.parent / "build"
POSITION = 10**11
HEIGHT = 10**16


def compile_solver(reference=None):
    BUILD.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=BUILD) as folder:
        dest = Path(folder) / "libheight_boxes.so"
        subprocess.run([os.environ.get("CXX", "g++"), "-std=gnu++17", "-O3", "-march=native", "-fPIC",
                        "-shared", str(HERE / "height_boxes.cpp"), "-o", str(dest),
                        "-lflint", "-lquadmath"], check=True)
        lib = ct.CDLL(str(dest))
    lib.guess.argtypes = [ct.c_int] + [ct.c_void_p]*4
    lib.certify.argtypes = [ct.c_int] + [ct.c_void_p]*5
    lib.certify_reference.argtypes = lib.certify.argtypes
    if reference is None:
        reference = os.environ.get("CHOCOLATE_REFERENCE") == "1"
    if reference:
        lib.certify = lib.certify_reference
    return lib


def bits(mask):
    """Indices of the set bits of a nonnegative integer, in increasing order."""
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask ^= b


@dataclass
class Sample:
    vertices: np.ndarray
    points: np.ndarray
    params: np.ndarray
    color: np.ndarray
    count: np.ndarray

    def inputs(self):
        return (len(self.points), self.points.ctypes.data, self.params.ctypes.data,
                self.color.ctypes.data, self.count.ctypes.data)


class Trees:
    def __init__(self, sequence, solver):
        self.lib = solver
        self.values = tuple(sorted([Fraction(0), Fraction(1), *sequence]))
        self.n = len(self.values)
        require(3 <= self.n <= 16384 and len(set(self.values)) == self.n, "distinct marks")
        require(self.values[0] == 0 and self.values[-1] == 1, "unit interval")
        idx = {v: i for i, v in enumerate(self.values)}
        self.seq = [idx[v] for v in sequence]
        self.locations = np.array(self.values, dtype=float)
        self.all = (1 << self.n)-1
        self.ends = 1 | (1 << (self.n-1))
        self.parents = [None]*self.n
        self.down = [1 << i for i in range(self.n)]
        self.up = self.down.copy()
        marks = [0, self.n-1]
        for j in self.seq:
            i = bisect_left(marks, j)
            l, r = marks[i-1], marks[i]
            a, b = self.values[l], self.values[r]
            require(self.values[j] == Fraction(a.numerator+b.numerator,
                                               a.denominator+b.denominator), "mediant")
            marks.insert(i, j)
            self.parents[j] = l, r
            self.up[j] |= self.up[l] | self.up[r]
        for j in reversed(self.seq):
            for k in self.parents[j]:
                self.down[k] |= self.down[j]
        self.color = tuple(c for c, m in word(self.values))
        self.samples = [None]

    def arguments(self, marks):
        values = [self.values[j] for j in marks]
        c, m = np.array(word(values), dtype=np.int32).T.copy()
        return self.locations[marks], c, m

    def guess(self, data, seed, t):
        v, c, m = data
        x = np.array(seed, dtype=np.float64, order="C", copy=True)
        p = np.dot(x, m*((c == 1).astype(int) - (c == 2)))
        y = Sample(v, x, np.array([t, log(max(p, 2.))], dtype=np.float64), c, m)
        if self.lib.guess(*y.inputs()) < 0:
            raise ValueError(f"no floating seed at size {len(x)}")
        return y

    def extend(self, marks, i):
        data = self.arguments(marks)
        if len(marks) == 3:
            return self.guess(data, [1., .25, -1.], 9.5)
        ref = self.samples[-1]
        for scale in (0, 1.08, 1.15, 1.03, 1.01, 1.5, 2.):
            try:
                return self.guess(data, insert_seed(ref.points, i-1, scale), ref.params[0])
            except ValueError:
                continue
        raise ValueError(f"no insertion at {self.values[marks[i]]}")

    def chain(self, pool, report=None):
        """Start ball checks as the floating sweep reaches each prefix."""
        marks = [0, self.n-1]
        jobs = deque()
        heights = [(0, 0)]

        def collect():
            z = jobs.popleft().result()
            i = len(heights)
            heights.append(tuple(map(int, z[-1])))
            if report and (i % 200 == 0 or i == len(self.seq)):
                report(i, heights[-1])

        for j in self.seq:
            i = bisect_left(marks, j)
            marks.insert(i, j)
            ref = self.extend(marks, i)
            self.samples.append(ref)
            jobs.append(pool.submit(self.certify, ref))
            while jobs and jobs[0].done():
                collect()
        while jobs:
            collect()
        return heights

    def certify(self, ref):
        n = len(ref.points)
        z = np.empty((n+1, 2), dtype=np.int64)
        rc = self.lib.certify(*ref.inputs(), z.ctypes.data)
        require(rc == 0, f"tree certificate at size {n}, error or source line {rc}")
        require(z[0].tolist() == [POSITION]*2 and z[n-1].tolist() == [-POSITION]*2,
                "position scale")
        return z

    def positions(self, mask):
        marks = list(bits(mask))
        require(3 <= len(marks) <= self.n, "tree size")
        data = self.arguments(marks)
        ref = self.samples[len(marks)-2]
        x = np.interp(data[0], ref.vertices, ref.points)
        sample = self.guess(data, x, ref.params[0])
        z = self.certify(sample)
        return {i: (int(a), int(b)) for i, (a, b) in zip(marks, z[:-1])}


def read_sequence():
    return [Fraction(v) for v in (HERE / "height_chain.txt").read_text().split()]
