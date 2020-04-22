#!/usr/bin/env python3

expected = "select command, parameters, timestamp_start from " \
           "commands_received " \
           "where parameters like \"%env-name=asd%\" " \
           "and parameters like \"%app=dsa%\" " \
           "ORDER BY timestamp_start DESC LIMIT 10;"
print(expected)

print ("========================================")

environment = "asd"
app_name = "dsa"
number_of_executions = 10

actual = "select command, parameters, timestamp_start from " \
         "commands_received " \
         "where parameters like \"%%env-name=%s%%\" " \
         "and parameters like \"%%app=%s%%\" " \
         "ORDER BY timestamp_start DESC LIMIT %s" % (environment, app_name, number_of_executions)

print(actual)
