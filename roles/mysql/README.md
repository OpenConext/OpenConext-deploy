Mysql
=========

This role can deploy a single node mysql database on debian or rocky based machines. It can also deploy a galera cluster to a set of rocky machines.


Role Variables
--------------

All role variable are include in the defaults/main.yml file.

The secrets that need to be provides are as follows:
Always:
  - mysql_root_password

If backup is enabled:
  - mysql_backup_password

If targeting a galera cluster:
  - mariadb_cluster_password
  - galera_clustercheck_password

Setting up a galera cluster
----------------

This role can be run on a gelara cluster to make sure the configuration is correct. For setting up a new cluster:

- optionally add an arbiter, use option arbiter_node: true in host_vars
- set galera_bootstrap_node
- set mysql_cluster: true in the host_vars or group_vars of the cluster members

 run the playbook "configure_galeracluster_playbook.yml" from surfconext, or run the mysql role providing "-e galera_configure_cluster_areyousure=yes -e setup_galera_cluster=true" as extra options. WARNING, running the new cluster setup on an existing cluster will break the cluster!

License
--------------

These files are licensed under version 2.0 of the Apache License, as described in the file [LICENSE](LICENSE).

Support
--------------

* You can ask questions on the [OpenConext mailing list](https://openconext.org/get-involved/mailing-lists/)
* Or you can join our [Slack Workspace](https://edu.nl/ocslk)

Todo
--------------

- [ ] Keys and certificates directory has galera in the path name but we also want to use the same tasks for mysql standalone ssl option, rename to something with mysql or mariadb
