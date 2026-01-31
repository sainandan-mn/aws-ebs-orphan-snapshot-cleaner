# AWS EBS Cost Optimizer

## Overview
This project implements a serverless AWS automation that detects and deletes orphaned EBS snapshots to reduce unnecessary storage costs. The workflow runs on a schedule using Amazon EventBridge and logs all activity to Amazon CloudWatch.

## Architecture
EventBridge → Lambda → EC2 API → CloudWatch Logs

## How It Works
1. Amazon EventBridge triggers the Lambda function on a fixed schedule.
2. The Lambda function lists all EBS snapshots in the account.
3. It checks whether the source EBS volume still exists or is attached to a running EC2 instance.
4. Orphaned snapshots are deleted automatically.
5. All actions are recorded in CloudWatch Logs for audit and debugging.

## AWS Services Used
- AWS Lambda
- Amazon EventBridge
- Amazon EC2
- AWS IAM
- Amazon CloudWatch

## IAM Permissions Required
The Lambda execution role uses least-privilege access:
- ec2:DescribeSnapshots  
- ec2:DescribeVolumes  
- ec2:DescribeInstances  
- ec2:DeleteSnapshot  

## Screenshots

### EventBridge Scheduler
![EventBridge](screenshots/01_eventbridge_scheduler.png)

### Lambda Trigger Mapping
![Lambda](screenshots/02_lambda_trigger_mapping.png)

### CloudWatch Execution Logs
![Logs](screenshots/03_cloudwatch_execution_logs.png)

### EBS Snapshots After Cleanup
![Snapshots](screenshots/04_ebs_snapshots_after_cleanup.png)

## Author
Sai Nandan MN
