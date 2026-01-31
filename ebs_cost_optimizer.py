import boto3

def lambda_handler(event, context):
    ec2 = boto3.client('ec2')

    print("Starting orphaned EBS snapshot scan")

    # Get all EBS snapshots owned by this account
    response = ec2.describe_snapshots(OwnerIds=['self'])

    # Get all running EC2 instances
    instances_response = ec2.describe_instances(
        Filters=[{'Name': 'instance-state-name', 'Values': ['running']}]
    )

    active_instance_ids = set()
    for reservation in instances_response['Reservations']:
        for instance in reservation['Instances']:
            active_instance_ids.add(instance['InstanceId'])

    deleted_count = 0
    skipped_count = 0

    # Process snapshots
    for snapshot in response['Snapshots']:
        snapshot_id = snapshot['SnapshotId']
        volume_id = snapshot.get('VolumeId')

        if not volume_id:
            ec2.delete_snapshot(SnapshotId=snapshot_id)
            print(f"Deleted snapshot {snapshot_id} (no associated volume)")
            deleted_count += 1
        else:
            try:
                volume_response = ec2.describe_volumes(VolumeIds=[volume_id])
                attachments = volume_response['Volumes'][0]['Attachments']

                if not attachments:
                    ec2.delete_snapshot(SnapshotId=snapshot_id)
                    print(f"Deleted snapshot {snapshot_id} (volume not attached)")
                    deleted_count += 1
                else:
                    skipped_count += 1

            except ec2.exceptions.ClientError as e:
                if e.response['Error']['Code'] == 'InvalidVolume.NotFound':
                    ec2.delete_snapshot(SnapshotId=snapshot_id)
                    print(f"Deleted snapshot {snapshot_id} (volume not found)")
                    deleted_count += 1
                else:
                    print(f"Error checking snapshot {snapshot_id}: {str(e)}")
                    skipped_count += 1

    print(f"Scan complete | Deleted: {deleted_count}, Skipped: {skipped_count}")
