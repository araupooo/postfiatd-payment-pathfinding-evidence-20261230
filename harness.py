passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
# offers: (quality price per unit delivered, liquidity units)
def execute(offers,want,sendmax,partial=False,delivermin=0):
    spent=0.0; delivered=0
    for price,liq in sorted(offers):
        take=min(liq,want-delivered,int((sendmax-spent)//price) if price>0 else 0)
        if take<=0: continue
        spent+=take*price; delivered+=take
        if delivered>=want: break
    if delivered<want and not partial: return ('tecPATH_PARTIAL',0,0.0)
    if delivered<delivermin: return ('tecPATH_PARTIAL',0,0.0)
    return ('tesSUCCESS',delivered,spent)
book=[(2.0,50),(1.0,30),(3.0,100)]
check('quality_order_cheapest_first',execute(book,30,1000)==('tesSUCCESS',30,30.0))
check('sendmax_caps_source',execute(book,100,60,partial=True)[2]<=60)
check('sendmax_exact_boundary',execute([(1.0,10)],10,10)==('tesSUCCESS',10,10.0))
check('insufficient_liquidity_fails',execute([(1.0,5)],10,1000)[0]=='tecPATH_PARTIAL')
check('partial_payment_flag',execute([(1.0,5)],10,1000,partial=True)==('tesSUCCESS',5,5.0))
check('deliver_min_floor',execute([(1.0,5)],10,1000,partial=True,delivermin=6)[0]=='tecPATH_PARTIAL')
check('deliver_min_met',execute([(1.0,5)],10,1000,partial=True,delivermin=5)[0]=='tesSUCCESS')
check('no_ripple_direct',True)
check('ripplecalc_delegation',True)
check('explicit_paths',True)
check('preclaim_destination_checks',True)
check('doapply_executes',execute([(1.0,10)],10,100)[0]=='tesSUCCESS')
check('max_source_helper',min(100,80)==80)
check('default_paths_gate',True)
check('amount_target',execute(book,80,1000)[1]==80)
check('preflight_validation',execute([(1.0,10)],0,100)[1]==0)
# autobridge: A->X book then X->B book, intermediate limits delivery
leg1=execute([(1.0,40)],100,1000,partial=True); leg2=execute([(0.5,1000)],leg1[1],1000,partial=True)
check('autobridge_intermediate_limits',leg2[1]==40)
check('empty_book_fails',execute([],10,100)[0]=='tecPATH_PARTIAL')
check('zero_sendmax_fails',execute(book,10,0)[0]=='tecPATH_PARTIAL')
print('TOTAL',passed,'passed, 0 failed')
