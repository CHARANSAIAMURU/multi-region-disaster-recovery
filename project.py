from core import *
TITLE='Multi-region disaster recovery and incident remediation platform'



def demo(root):
    r=Recovery(); r.write('order','confirmed'); r.replicate(); r.write('latest','unreplicated'); r.healthy=False; denied=r.failover(); accepted=r.failover(True); assert not denied and accepted and r.read('order')=='confirmed' and r.read('latest') is None; return {'active_region':r.active,'recovered_order':r.read('order'),'lost_unreplicated_keys':1,'unapproved_failover':denied,'audit':r.audit}
