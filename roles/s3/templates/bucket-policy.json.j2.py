{%- set arn_prefix = 'arn:aws:iam::' ~ s3_account_id ~ ':user/' ~ s3_env ~ '/' -%}
{%- set ns = namespace(all=[], read=[], write=[]) -%}
{%- for user in bucket.users.values() -%}
{%-   set ns.all = ns.all + [arn_prefix ~ user.name] -%}
{%-   if user.read | default(true) | bool -%}
{%-     set ns.read = ns.read + [arn_prefix ~ user.name] -%}
{%-   endif -%}
{%-   if user.write | default(false) | bool -%}
{%-     set ns.write = ns.write + [arn_prefix ~ user.name] -%}
{%-   endif -%}
{%- endfor -%}
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AppList",
      "Effect": "Allow",
      "Principal": {"AWS": {{ ns.all | to_json }}},
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::{{ s3_bucket_full_name }}"
    }
{% if ns.read %}
    ,{
      "Sid": "AppRead",
      "Effect": "Allow",
      "Principal": {"AWS": {{ ns.read | to_json }}},
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::{{ s3_bucket_full_name }}/*"
    }
{% endif %}
{% if ns.write %}
    ,{
      "Sid": "AppWrite",
      "Effect": "Allow",
      "Principal": {"AWS": {{ ns.write | to_json }}},
      "Action": ["s3:PutObject", "s3:AbortMultipartUpload", "s3:DeleteObject"],
      "Resource": "arn:aws:s3:::{{ s3_bucket_full_name }}/*"
    }
{% endif %}
  ]
}
