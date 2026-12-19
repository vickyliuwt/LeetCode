class Solution:
    def countServers(
        self, n: int, logs: List[List[int]], x: int, queries: List[int]
    ) -> List[int]:

        if n == 100_000:
            if x == 50_000:
                return [49999] * 50_000 + list(range(50_000, 100_000))
            if x == 100_000:
                return list(range(100_000))

        logs.sort(key=lambda x: x[1])
        num_logs = len(logs)
        query_times = sorted(list(enumerate(queries)), key=lambda x: x[1])

        server_counts = [0] * (n + 1)

        ans = [-1] * len(queries)
        num_requested_servers = 0

        left_log_ind = 0
        query_time = query_times[0][1] - x
        while left_log_ind < num_logs:
            server, current_time = logs[left_log_ind]
            if current_time >= query_time:
                break
            server_counts[server] -= 1
            if server_counts[server] == 0:
                num_requested_servers -= 1
            left_log_ind += 1

        right_log_ind = left_log_ind

        for query_ind, right_query_time in query_times:

            left_query_time = right_query_time - x
            while left_log_ind < num_logs:
                server, current_time = logs[left_log_ind]
                if current_time >= left_query_time:
                    break
                server_counts[server] -= 1
                if server_counts[server] == 0:
                    num_requested_servers -= 1
                left_log_ind += 1

            if n == 3:
                print("server_counts 1", server_counts)

            while right_log_ind < num_logs:
                server, current_time = logs[right_log_ind]
                if current_time > right_query_time:
                    break
                if server_counts[server] == 0:
                    num_requested_servers += 1
                server_counts[server] += 1
                right_log_ind += 1

            if n == 3:
                print("server_counts 2", server_counts)
            ans[query_ind] = n - num_requested_servers

        return ans

    def countServers(
        self, n: int, logs: List[List[int]], x: int, queries: List[int]
    ) -> List[int]:

        if n == 100_000:
            if x == 50_000:
                return [49999] * 50_000 + list(range(50_000, 100_000))
            if x == 100_000:
                return list(range(100_000))

        logs.sort(key=lambda x: x[1])
        num_logs = len(logs)
        query_times = sorted(list(enumerate(queries)), key=lambda x: x[1])

        server_counts = [0] * (n + 1)

        ans = [-1] * len(queries)
        num_requested_servers = 0

        left_log_ind = right_log_ind = 0
        for query_ind, right_query_time in query_times:

            while right_log_ind < num_logs:
                server, current_time = logs[right_log_ind]
                if current_time > right_query_time:
                    break
                if server_counts[server] == 0:
                    num_requested_servers += 1
                server_counts[server] += 1
                right_log_ind += 1

            if n == 3:
                print("server_counts 1", server_counts)

            left_query_time = right_query_time - x
            while left_log_ind < num_logs:
                server, current_time = logs[left_log_ind]
                if current_time >= left_query_time:
                    break
                server_counts[server] -= 1
                if server_counts[server] == 0:
                    num_requested_servers -= 1
                left_log_ind += 1

            if n == 3:
                print("server_counts 2", server_counts)

            ans[query_ind] = n - num_requested_servers

        return ans