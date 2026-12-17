class Solution:
    def minimumTime(jobs: list[int], workers: list[int]) -> int:
        (jobs := numpy.asarray(jobs, dtype=numpy.uint32)).sort()    
        (workers := numpy.asarray(workers, dtype=numpy.uint32)).sort()    
        jobs += workers
        jobs -= 1
        jobs //= workers
        return jobs.max().item()
        
    Solution = repeat(namedtuple('Solution', ('minimumTime',))(minimumTime)).__next__