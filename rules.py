"""
Great Expectations rules

orders schema:
row_id, timestamp, customer_id, order_amount, status

Timestamp format: 2026-03-05T23:54:31

Expectations you can use (the dashboard colours rows for these six):
-----------------------------------------------------------------------
ExpectColumnValuesToNotBeNull(column=...)
ExpectColumnValuesToBeBetween(column=..., min_value=..., max_value=...)
ExpectColumnValuesToBeInSet(column=..., value_set=[...])
ExpectColumnValueLengthsToBeBetween(column=..., min_value=..., max_value=...)
ExpectColumnValuesToBeUnique(column=...)
ExpectColumnValuesToMatchRegex(column=..., regex=r"...")
-----------------------------------------------------------------------
Save the file - the dashboard picks up your changes on the next sweep.
"""
import great_expectations as gx


def get_warnings(suite):
    """
    WARNING rules - rows that break these turn AMBER on the dashboard.
    A warning means the row is suspicious but not necessarily rejected.
    """

    # Example - this rule is already switched on. Use it as your model.
    #           A good timestamp like 2026-03-05T23:54:31 is always 19 characters.
    #           Anything shorter or longer is malformed: it won't break the pipeline
    #           today, but it will cause problems when anything sorts or filters by time.
    suite.add_expectation(
        gx.expectations.ExpectColumnValueLengthsToBeBetween(
            column="timestamp",
            min_value=19,
            max_value=19
        )
    )

    # Step 6 - Your own warning
    #           What is suspicious in this data, but not wrong enough to reject?
    #~~~~~~~~~~~~~~~~~~~~~~~~~~~~>>>

    return suite


def get_failures(suite):
    """
    FAIL rules - rows that break these turn RED on the dashboard.
    Write each rule yourself, using the example in get_warnings() as your model.
    """

    # Step 1 - Every order must have a customer ID.
    #           Without one, the order can't be linked to an account - it's unusable.
    #   Use: ExpectColumnValuesToNotBeNull on customer_id
    #~~~~~~~~~~~~~~~~~~~~~~~~~~~~>>>

    # Step 2 - Order amounts must be between 0 and 999.99.
    #           Negative values mean the data is corrupted; very high values are likely entry errors.
    #   Use: ExpectColumnValuesToBeBetween on order_amount
    #~~~~~~~~~~~~~~~~~~~~~~~~~~~~>>>

    # Step 3 - Status must be one of NEW, PAID, SHIPPED or REFUNDED.
    #           Anything else means the pipeline received a value it doesn't know how to process.
    #   Use: ExpectColumnValuesToBeInSet on status
    #~~~~~~~~~~~~~~~~~~~~~~~~~~~~>>>

    # Step 4 - Customer IDs must be between 4 and 12 characters.
    #           A valid ID like CUST1234 is 8 characters. Anything much longer
    #           suggests corrupted or injected data.
    #   Use: ExpectColumnValueLengthsToBeBetween on customer_id
    #~~~~~~~~~~~~~~~~~~~~~~~~~~~~>>>

    # Step 5 - Your own rules
    #~~~~~~~~~~~~~~~~~~~~~~~~~~~~>>>

    return suite
