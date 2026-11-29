def split_bill(total,people,tip_percent=10):
    t_with_tip=total+(total*(tip_percent/100))
    shared_bill = t_with_tip/people
    print(shared_bill)
    return


split_bill(3000,4)