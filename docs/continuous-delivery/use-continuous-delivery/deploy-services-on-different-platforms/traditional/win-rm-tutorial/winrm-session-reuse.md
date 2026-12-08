---
title: "winrm-session-reuse"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-session-reuse.md
depth: 5
in_degree: 2
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How the session pool shares and removes sessions
- How to tune the pool with delegate environment variables
- How to read the session pool logs and monitor pool statistics
- How to fix common session reuse problems

## Before you beginDirect link to heading(before-you-begin)
- Use NTLM authentication. Session reuse does not support Kerberos.
- Review the [WinRM infrastructure](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-infrastructure.md) settings that define the host and credential for a session group.

This feature requires:
- Feature flag `CDS_SHARED_SESSION_WINRM_NTLM_NG` enabled for your account
- Minimum delegate version: 889xx

Contact [Harness Support](mailto:support@harness.io) to enable the feature flag.

By default, Harness creates a new WinRM connection for every command step in a pipeline. Some environments use Just Enough Administration \(JEA\) or have high session setup overhead. In those environments, each new session can take 30 seconds to over a minute to establish. A pipeline with many steps pays this cost on every run.

With session reuse enabled, Harness keeps a session pool on the delegate. When a command step runs, Harness checks the pool for an idle session to the same host that uses the same WinRM credential. If one is available, Harness reuses it and skips the connection setup. The pipeline logs show `Reusing shared WinRM session` when Harness uses a pooled session. They show `Creating new shared WinRM session` when Harness opens a new one.

## Supported authentication methodsDirect link to heading(supported-authentication-methods)

Session reuse supports only **NTLM authentication**. Kerberos authentication does not support session pooling. It relies on an external, process-based model that Harness cannot pool.

## How sessions are pooledDirect link to heading(how-sessions-are-pooled)

Harness organizes the pool into **session groups**. The WinRM credential \(host and username\) is the key for each group, so Harness never shares sessions across different credentials or hosts. A group can hold many idle sessions. Any command step that uses the same credential can take any idle session in the group.

When the pool reaches its maximum capacity, Harness removes the oldest idle session to make room for new connections. If every session in the pool is in use, Harness creates a new session but does not add it to the pool. Harness closes that session when the command completes.

A background cleanup thread runs periodically. It removes stale or idle sessions that have exceeded the idle timeout. When the delegate shuts down, a shutdown hook closes all pooled sessions. None of this cleanup needs manual action.

**Error handling**

When a session hits an error during command execution, Harness decides whether to keep the session based on the error type:
- **Connection errors** \(network failures, SSL errors, connection resets, socket errors\): Harness removes the session from the pool and closes it, because the connection is no longer valid.
- **Command execution errors** \(PowerShell script failures, non-zero exit codes\): Harness keeps the session in the pool for reuse, because the connection is still valid. Only the command failed, not the session.

## Session sharing scopeDirect link to heading(session-sharing-scope)

The pool is shared across the whole delegate, based on credentials:
- Harness reuses sessions across **all command steps** that use the same host and WinRM credential.
- **Different pipeline executions** that run at the same time on the same delegate can share sessions.
- Each command step takes a session from the pool, runs its commands, and returns the session to the pool for the next step.
- Two steps never use a session **at the same time**. Each session runs one command at a time, which keeps steps isolated.

Delegate-wide pooling reduces connection overhead when many pipelines deploy to the same Windows servers.

## Configure the session poolDirect link to heading(configure-the-session-pool)

Tune the session pool with the following delegate environment variables:

Environment variable

Default

Description

`WINRM_SESSION_POOL_MAX_SESSIONS`

`100`

Maximum number of sessions held in the pool at one time. When the pool reaches capacity, the oldest idle session is evicted to make room for new connections.

`WINRM_SESSION_POOL_IDLE_TIMEOUT_SECONDS`

`600` \(10 min\)

How long an idle session can remain in the pool before the cleanup thread removes it. Sessions that exceed this timeout are closed and removed during the next cleanup cycle.

`WINRM_SESSION_POOL_CLEANUP_INTERVAL_SECONDS`

`300` \(5 min\)

How frequently the cleanup thread scans the pool and removes sessions that have exceeded the idle timeout.

Set these variables on your Harness Delegate. Changes take effect after the delegate restarts.

## Read the session pool logsDirect link to heading(read-the-session-pool-logs)

Each log line from a pooled session includes the group ID and session ID in this format:

For example:

In this example:
- **Group ID** \(`303541`\): Identifies the session group. All sessions with the same group ID share the same host and credential.
- **Session ID** \(`d9566f`\): Identifies one session. Use it to follow that session across multiple command steps.

These identifiers help you match log lines across steps and trace which session ran each command.

## Monitor the session poolDirect link to heading(monitor-the-session-pool)

The delegate logs pool statistics during each cleanup cycle. Look for log lines like this:

These metrics help you:
- **Verify sessions are being reused**: Check that `totalSessions` is greater than zero and `inUse` rises during deployments.
- **Detect pool capacity issues**: If `totalSessions` stays at `WINRM_SESSION_POOL_MAX_SESSIONS`, consider increasing the pool size.
- **Identify cleanup problems**: If `stale` sessions build up, review your idle timeout settings. Also check for connection issues that block cleanup.

## TroubleshootingDirect link to heading(troubleshooting)

The following entries describe common WinRM session reuse issues and how to fix them.

WinRM sessions are not being reused and Harness keeps creating new shared sessions on the delegate

Confirm that the `CDS_SHARED_SESSION_WINRM_NTLM_NG` feature flag is enabled. Verify that you use NTLM authentication, because Harness does not pool Kerberos sessions. Make sure the host and credential are identical so sessions share the same group. Review the delegate logs for `POOL_HIT` and `POOL_MISS` messages. They appear only with debug logging enabled.

Harness reports WinRM session pool capacity warnings because the session pool is full

Increase `WINRM_SESSION_POOL_MAX_SESSIONS`. Reduce `WINRM_SESSION_POOL_IDLE_TIMEOUT_SECONDS` to free capacity faster, and keep it higher than `WINRM_SESSION_POOL_CLEANUP_INTERVAL_SECONDS`. Fix any persistent connection errors that stop sessions from returning to the pool.

Increased WinRM connection errors occur after enabling session reuse on the Harness delegate

Increase the MaxShellsPerUser limit on target hosts and allow persistent WinRM connections through your firewall. If the network ends idle connections too early, decrease `WINRM_SESSION_POOL_IDLE_TIMEOUT_SECONDS`.

## Next stepsDirect link to heading(next-steps)
- [WinRM infrastructure](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-infrastructure.md): Review the WinRM credential and host settings that define a session group.
- [WinRM deployment best practices for endpoint detection and response \(EDR\) and antivirus](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/winrm-edr-antivirus-best-practices.md): Tune endpoint protection without disabling it.

| [Previous IIS deployments with WinRM](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-iis-deployments.md) | [Next SSH and WinRM FAQs](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/ssh-winrm-faqs.md) |

Last updated 20 hours ago

Was this helpful?
```
[<host>:<port>/<user>#<groupId>-<sessionId>]
```
```
[ec2-54-225-189-86.compute-1.amazonaws.com:5985/Administrator#303541-d9566f]
```
```
SharedWinRM session pool statistics: groups=3, totalSessions=12, inUse=4, idle=8, stale=0
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

WinRM session reuse keeps a pool of Windows New Technology LAN Manager \(NTLM\) sessions on the delegate, so command steps do not open a new connection each time. This topic explains how the pool works and how to configure and monitor it.