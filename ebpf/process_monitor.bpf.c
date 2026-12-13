
#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>
#include <bpf/bpf_tracing.h>

char LICENSE[] SEC("license") = "GPL";

/*
 * KernelGuard basic eBPF monitoring program.
 * This program observes process execution events.
 */

SEC("tracepoint/sched/sched_process_exec")
int monitor_process_exec(void *ctx)
{
    bpf_printk("KernelGuard: Process execution event detected");
    return 0;
}
