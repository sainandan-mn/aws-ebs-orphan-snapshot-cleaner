# AWS EBS Cost Optimizer   
**Automated cost optimization for AWS EBS using serverless architecture**

---

## Overview

EBS snapshots continue to generate storage costs even after the EC2 instance or EBS volume that created them has been deleted. In fast-moving cloud environments, this leads to silent cost leakage that often goes unnoticed.

This project implements a **fully automated, serverless cleanup system** that detects and deletes orphaned EBS snapshots on a fixed schedule using AWS-native services. All actions are logged for visibility, auditability, and operational confidence.

---

## Architecture

![Architecture Diagram](screenshots/architecture_diagram.png)

**Flow:**  
Amazon EventBridge → AWS Lambda → Amazon EC2 / EBS APIs → Amazon CloudWatch Logs

---

## Problem Statement

In real AWS environments:

- Engineers delete EC2 instances assuming all related storage is removed  
- EBS volumes may be deleted  
- But **snapshots remain indefinitely in AWS-managed storage**  
- These snapshots continue to incur monthly charges  

Over time, especially in development, QA, and CI/CD-heavy accounts, orphaned snapshots accumulate and create **hidden cost growth with zero operational value**.

---

## Solution Overview

This system runs as a scheduled serverless workflow that:

- Scans all EBS snapshots owned by the AWS account  
- Validates whether the source EBS volume still exists  
- Checks whether the volume is attached to a running EC2 instance  
- Automatically deletes snapshots that are confirmed orphaned  
- Logs every action to CloudWatch for audit and troubleshooting  

This ensures continuous and hands-free cost optimization.

---

## Technology Stack

- **AWS Lambda** – Serverless execution engine  
- **Amazon EventBridge** – Scheduler for automation  
- **Amazon EC2 / EBS APIs** – Snapshot and volume discovery  
- **Amazon CloudWatch Logs** – Observability and auditing  
- **Python (boto3)** – AWS SDK and automation logic  

---

## Workflow

1. EventBridge triggers the Lambda function on a fixed schedule  
2. Lambda retrieves all snapshots owned by the account  
3. Lambda checks whether the associated EBS volume exists  
4. If the volume is missing or detached from any running EC2 instance:  
   - The snapshot is classified as orphaned  
   - The snapshot is deleted  
5. All results and actions are logged to CloudWatch Logs  

---

## Cost Optimization Impact

This system prevents:

- Ongoing charges for unused snapshot storage  
- Accumulation of stale backup data  
- Manual auditing of cloud storage usage  

In production AWS environments, this can lead to **measurable monthly cost savings**, especially in fast-changing infrastructure environments.

---

## Project Structure
aws-ebs-orphan-snapshot-cleaner/
│
├── ebs_cost_optimizer.py
├── README.md
└── screenshots/
├── architecture_diagram.png
├── 01_eventbridge_scheduler.png
├── 02_lambda_trigger_mapping.png
├── 03_cloudwatch_execution_logs.png
├── 04_ebs_snapshots_before_cleanup.png
└── 05_ebs_snapshots_after_cleanup.png

---

## Proof of Execution

### EventBridge Scheduler
![EventBridge](screenshots/01_eventbridge_scheduler.png)

### Lambda Trigger Mapping
![Lambda](screenshots/02_lambda_trigger_mapping.png)

### CloudWatch Execution Logs
![Logs](screenshots/03_cloudwatch_execution_logs.png)

### Snapshots Before Cleanup
![Before](screenshots/04_ebs_snapshots_before_cleanup.png)

### Snapshots After Cleanup
![After](screenshots/05_ebs_snapshots_after_cleanup.png)

---

## IAM Permissions Required

The Lambda execution role follows least-privilege access:

- `ec2:DescribeSnapshots`  
- `ec2:DescribeVolumes`  
- `ec2:DescribeInstances`  
- `ec2:DeleteSnapshot`  
- `logs:CreateLogGroup`  
- `logs:CreateLogStream`  
- `logs:PutLogEvents`  

---

## Key Learning Outcomes

- Event-driven serverless system design  
- AWS cost optimization strategies  
- IAM least-privilege policy design  
- Cloud observability using CloudWatch  
- Safe automation in production cloud environments  

---

## Future Enhancements

- Snapshot age-based retention policies  
- Dry-run mode for enterprise safety  
- Slack or email notifications for deleted resources  
- Multi-region snapshot scanning  
- Tag-based snapshot protection rules  

---

## Author

**Sai Nandan MN**  
Cloud Engineering | Serverless Automation | AWS Cost Optimization
