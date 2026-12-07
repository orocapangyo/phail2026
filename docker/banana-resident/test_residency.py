import os
import subprocess
import sys
import unittest

from residency import Residency, WorkerProcesses


class ResidencyTests(unittest.TestCase):
    def test_fallback_never_moves_either_worker(self):
        calls = []
        residency = Residency(lambda worker, action: calls.append((worker, action)), lambda _: False)
        residency.select("molmoact2")
        residency.select("molmobot")
        residency.select("pi05")
        residency.select("molmoact2")
        residency.select("pi05")
        residency.select("molmobot")
        self.assertEqual(calls, [
            ("pi05", "park"), ("molmobot", "activate"),
            ("molmobot", "park"), ("pi05", "activate"),
            ("pi05", "park"), ("molmobot", "activate"),
        ])

    def test_uncertain_activation_requires_parking_the_other_worker_again(self):
        calls = []
        fail = True
        def command(worker, action):
            nonlocal fail
            calls.append((worker, action))
            if worker == 'pi05' and action == 'activate' and fail:
                fail = False
                raise TimeoutError
        residency = Residency(command, lambda _: False)
        residency.select('molmobot')
        with self.assertRaises(TimeoutError):
            residency.select('pi05')
        residency.select('molmobot')
        self.assertEqual(calls[-2:], [('pi05', 'park'), ('molmobot', 'activate')])

    def test_parking_error_never_starts_second_worker(self):
        def command(worker, action):
            self.assertEqual((worker, action), ('molmobot', 'park'))
            raise ConnectionError
        with self.assertRaises(ConnectionError):
            Residency(command, lambda _: False).select('pi05')


    def test_dead_worker_is_rejected_before_parking_healthy_worker(self):
        for dead, healthy in [('pi05', 'molmobot'), ('molmobot', 'pi05')]:
            with self.subTest(dead=dead):
                calls = []
                exited = set()
                r = Residency(lambda worker, op: calls.append((worker, op)), exited.__contains__)
                r.select(healthy)
                exited.add(dead)
                calls.clear()
                with self.assertRaisesRegex(ChildProcessError, dead):
                    r.select(dead)
                r.select(healthy)
                r.select('molmoact2')
                self.assertEqual(calls, [])

    def test_dead_active_worker_is_skipped_only_after_confirmed_exit(self):
        for dead, healthy in [('pi05', 'molmobot'), ('molmobot', 'pi05')]:
            with self.subTest(dead=dead):
                exited = set()
                calls = []
                r = Residency(lambda worker, op: calls.append((worker, op)), exited.__contains__)
                r.select(dead)
                exited.add(dead)
                with self.assertRaisesRegex(ChildProcessError, dead):
                    r.select(dead)
                calls.clear()
                r.select(healthy)
                self.assertEqual(calls, [(healthy, 'activate')])

    def test_park_timeout_with_live_process_is_never_treated_as_eviction(self):
        def command(worker, op):
            calls.append((worker, op))
            if op == 'park':
                raise TimeoutError
        calls = []
        r = Residency(command, lambda _: False)
        with self.assertRaises(TimeoutError):
            r.select('pi05')
        self.assertEqual(calls, [('molmobot','park')])
        self.assertIsNone(r.active)

    def test_worker_exit_during_park_can_be_reconciled(self):
        alive = {'pi05': True, 'molmobot': True}
        calls = []
        def command(worker, op):
            calls.append((worker, op))
            if op == 'park':
                alive[worker] = False
                raise ConnectionResetError
        r = Residency(command, lambda name: not alive[name])
        r.select('pi05')
        self.assertEqual(calls, [('molmobot', 'park'), ('pi05', 'activate')])
        self.assertEqual(r.active, 'pi05')

    def test_pidfd_observes_real_exit(self):
        with subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']) as worker:
            processes = WorkerProcesses({'pi05': worker.pid, 'molmobot': os.getpid()})
            try:
                self.assertFalse(processes.exited('pi05'))
                worker.terminate()
                worker.wait(timeout=5)
                self.assertTrue(processes.exited('pi05'))
                self.assertFalse(processes.exited('molmobot'))
            finally:
                processes.close()
                worker.kill()


if __name__ == '__main__':
    unittest.main()
