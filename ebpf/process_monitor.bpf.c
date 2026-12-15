
#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>
#include <bpf/bpf_tracing.h>

#define TASK_COMM_LEN 16

char LICENSE[] SEC("license") = "GPL";

SEC("tracepoint/sched/sched_process_exec")
int monitor_process_exec(void *ctx)
{
    __u32 pid = (__u32)(bpf_get_current_pid_tgid() >> 32);
    char comm[TASK_COMM_LEN] = {};

    bpf_get_current_comm(&comm, sizeof(comm));

    bpf_printk("KernelGuard: PID=%u COMM=%s", pid, comm);

    return 0;
}
