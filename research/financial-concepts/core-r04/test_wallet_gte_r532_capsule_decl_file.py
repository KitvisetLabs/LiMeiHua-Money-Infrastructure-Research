import unittest
from wallet_gte_r532_capsule_decl_file import check_file532
from wallet_gte_r531_capsule_stat_decl import decl531, check_decl531
from wallet_gte_r530_capsule_decl_file_meta import meta530, check_meta530
from wallet_gte_r529_capsule_decl_file import check_file529
from wallet_gte_r528_capsule_stat_decl import decl528, check_decl528
from wallet_gte_r527_capsule_decl_file_meta import meta527, check_meta527
from wallet_gte_r526_capsule_decl_file import check_file526
from wallet_gte_r525_capsule_stat_decl import decl525, check_decl525
from wallet_gte_r524_capsule_decl_file_meta import meta524, check_meta524
from wallet_gte_r523_capsule_decl_file import check_file523
from wallet_gte_r522_capsule_stat_decl import decl522, check_decl522
from wallet_gte_r521_capsule_decl_file_meta import meta521, check_meta521
from wallet_gte_r520_capsule_decl_file import check_file520
from wallet_gte_r519_capsule_stat_decl import decl519, check_decl519
from wallet_gte_r518_capsule_decl_file_meta import meta518, check_meta518
from wallet_gte_r517_capsule_decl_file import check_file517
from wallet_gte_r516_capsule_stat_decl import decl516, check_decl516
from wallet_gte_r515_capsule_decl_file_meta import meta515, check_meta515
from wallet_gte_r514_capsule_decl_file import check_file514
from wallet_gte_r513_capsule_stat_decl import decl513, check_decl513
from wallet_gte_r512_capsule_decl_file_meta import meta512, check_meta512
from wallet_gte_r511_capsule_decl_file import check_file511
from wallet_gte_r510_capsule_stat_decl import check_decl510,decl510
from wallet_gte_r509_capsule_decl_file_meta import check_meta509,meta509
from wallet_gte_r508_capsule_decl_file import check_file508
from wallet_gte_r507_capsule_stat_decl import check_decl507,decl507
from wallet_gte_r506_capsule_decl_file_meta import check_meta506,meta506
from wallet_gte_r505_capsule_decl_file import check_file505
from wallet_gte_r504_capsule_stat_decl import check_decl504,decl504
from wallet_gte_r503_capsule_decl_file_meta import check_meta503,meta503
from wallet_gte_r502_capsule_decl_file import check_file502
from wallet_gte_r501_capsule_stat_decl import check_decl501,decl501
from wallet_gte_r500_capsule_decl_file_meta import check_meta500,meta500
from wallet_gte_r499_capsule_decl_file import check_file499
from wallet_gte_r498_capsule_stat_decl import check_decl498,decl498
from wallet_gte_r497_capsule_decl_file_meta import check_meta497,meta497
from wallet_gte_r496_capsule_decl_file import check_file496
from wallet_gte_r495_capsule_stat_decl import check_decl495,decl495
from wallet_gte_r494_capsule_decl_file_meta import check_meta494,meta494
from wallet_gte_r493_capsule_decl_file import check_file493
from wallet_gte_r492_capsule_stat_decl import check_decl492,decl492
from wallet_gte_r491_capsule_decl_file_meta import check_meta491,meta491
from wallet_gte_r490_capsule_decl_file import check_file490
from wallet_gte_r489_capsule_stat_decl import check_decl489,decl489
from wallet_gte_r488_capsule_decl_file_meta import check_meta488,meta488
from wallet_gte_r487_capsule_decl_file import check_file487
from wallet_gte_r486_capsule_stat_decl import check_decl486,decl486
from wallet_gte_r485_capsule_decl_file_meta import check_meta485,meta485
from wallet_gte_r484_capsule_decl_file import check_file484
from wallet_gte_r483_capsule_stat_decl import check_decl483,decl483
from wallet_gte_r482_capsule_decl_file_meta import check_meta482,meta482
from wallet_gte_r481_capsule_decl_file import check_file481
from wallet_gte_r480_capsule_stat_decl import check_decl480,decl480
from wallet_gte_r479_capsule_decl_file_meta import check_meta479,meta479
from wallet_gte_r478_capsule_decl_file import check_file478
from wallet_gte_r477_capsule_stat_decl import check_decl477,decl477
from wallet_gte_r476_capsule_decl_file_meta import check_meta476,meta476
from wallet_gte_r475_capsule_decl_file import check_file475
from wallet_gte_r474_capsule_stat_decl import check_decl474,decl474
from wallet_gte_r473_capsule_decl_file_meta import check_meta473,meta473
from wallet_gte_r472_capsule_decl_file import check_file472
from wallet_gte_r471_capsule_stat_decl import check_decl471,decl471
from wallet_gte_r470_capsule_decl_file_meta import check_meta470,meta470
from wallet_gte_r469_capsule_decl_file import check_file469
from wallet_gte_r468_capsule_stat_decl import check_decl468,decl468
from wallet_gte_r467_capsule_decl_file_meta import check_meta467,meta467
from wallet_gte_r466_capsule_decl_file import check_file466
from wallet_gte_r465_capsule_stat_decl import check_decl465,decl465
from wallet_gte_r464_capsule_decl_file_meta import check_meta464,meta464
from wallet_gte_r463_capsule_decl_file import check_file463
from wallet_gte_r462_capsule_stat_decl import check_decl462,decl462
from wallet_gte_r461_capsule_decl_file_meta import check_meta461,meta461
from wallet_gte_r460_capsule_decl_file import check_file460
from wallet_gte_r459_capsule_stat_decl import check_decl459,decl459
from wallet_gte_r458_capsule_decl_file_meta import check_meta458,meta458
from wallet_gte_r457_capsule_decl_file import check_file457
from wallet_gte_r456_capsule_stat_decl import check_decl456,decl456
from wallet_gte_r455_capsule_decl_file_meta import check_meta455,meta455
from wallet_gte_r454_capsule_decl_file import check_file454
from wallet_gte_r453_capsule_stat_decl import check_decl453,decl453
from wallet_gte_r452_capsule_decl_file_meta import check_meta452,meta452
from wallet_gte_r451_capsule_decl_file import check_file451
from wallet_gte_r450_capsule_stat_decl import check_decl450,decl450
from wallet_gte_r449_capsule_decl_file_meta import check_meta449,meta449
from wallet_gte_r448_capsule_decl_file import check_file448
from wallet_gte_r447_capsule_stat_decl import check_decl447,decl447
from wallet_gte_r446_capsule_decl_file_meta import check_meta446,meta446
from wallet_gte_r445_capsule_decl_file import check_file445
from wallet_gte_r444_capsule_stat_decl import check_decl444,decl444
from wallet_gte_r443_capsule_decl_file_meta import check_meta443,meta443
from wallet_gte_r442_capsule_decl_file import check_file442
from wallet_gte_r441_capsule_stat_decl import check_decl441,decl441
from wallet_gte_r440_capsule_decl_file_meta import check_meta440,meta440
from wallet_gte_r439_capsule_decl_file import check_file439
from wallet_gte_r438_capsule_stat_decl import check_decl438,decl438
from wallet_gte_r437_capsule_decl_file_meta import check_meta437,meta437
from wallet_gte_r436_capsule_decl_file import check_file436
from wallet_gte_r435_capsule_stat_decl import check_decl435,decl435
from wallet_gte_r434_capsule_decl_file_meta import check_meta434,meta434
from wallet_gte_r433_capsule_decl_file import check_file433
from wallet_gte_r432_capsule_stat_decl import check_decl432,decl432
from wallet_gte_r431_capsule_decl_file_meta import check_meta431,meta431
from wallet_gte_r430_capsule_decl_file import check_file430
from wallet_gte_r429_capsule_stat_decl import check_decl429,decl429
from wallet_gte_r428_capsule_decl_file_meta import check_meta428,meta428
from wallet_gte_r427_capsule_decl_file import check_file427
from wallet_gte_r426_capsule_stat_decl import check_decl426,decl426
from wallet_gte_r425_capsule_decl_file_meta import check_meta425,meta425
from wallet_gte_r424_capsule_decl_file import check_file424
from wallet_gte_r423_capsule_stat_decl import check_decl423,decl423
from wallet_gte_r422_capsule_decl_file_meta import check_meta422,meta422
from wallet_gte_r421_capsule_decl_file import check_file421
from wallet_gte_r420_capsule_stat_decl import check_decl420,decl420
from wallet_gte_r419_capsule_decl_file_meta import check_meta419,meta419
from wallet_gte_r418_capsule_decl_file import check_file418
from wallet_gte_r417_capsule_stat_decl import check_decl417,decl417
from wallet_gte_r416_capsule_decl_file_meta import check_meta416,meta416
from wallet_gte_r415_capsule_decl_file import check_file415
from wallet_gte_r414_capsule_stat_decl import check_decl414,decl414
from wallet_gte_r413_obs_decl_file_meta import check_meta413,meta413
from wallet_gte_r412_obs_meta_decl_file import check_file412,capsule412
from wallet_gte_r411_obs_decl_file_meta import check_meta411,meta411
from wallet_gte_r410_obs_meta_decl_file import check_file410
from wallet_gte_r409_obs_meta_decl import check_decl409,decl409
from wallet_gte_r408_obs_decl_file_meta import check_meta408,meta408
from wallet_gte_r407_obs_meta_decl_file import check_file407
from wallet_gte_r406_obs_meta_decl import check_decl406,decl406
from wallet_gte_r405_obs_decl_file_meta import check_meta405,meta405
from wallet_gte_r404_obs_meta_decl_file import check_file404
from wallet_gte_r403_obs_meta_decl import check_decl403,decl403
from wallet_gte_r402_obs_decl_file_meta import check_meta402,meta402
from wallet_gte_r401_obs_meta_decl_file import check_file401
from wallet_gte_r400_obs_meta_decl import check_decl400,decl400
from wallet_gte_r399_obs_decl_file_meta import check_meta399,meta399
from wallet_gte_r398_obs_meta_decl_file import check_file398
from wallet_gte_r397_obs_meta_decl import check_decl397,decl397
from wallet_gte_r396_obs_decl_file_meta import check_meta396,meta396
from wallet_gte_r395_obs_meta_decl_file import check_file395
from wallet_gte_r394_obs_meta_decl import check_decl394,decl394
from wallet_gte_r393_obs_decl_file_meta import check_meta393,meta393
from wallet_gte_r392_obs_meta_decl_file import check_file392
from wallet_gte_r391_obs_meta_decl import check_decl391,decl391
from wallet_gte_r390_obs_decl_file_meta import check_meta390,meta390
from wallet_gte_r389_obs_meta_decl_file import check_file389
from wallet_gte_r388_obs_meta_decl import check_decl388,decl388
from wallet_gte_r387_obs_decl_file_meta import check_meta387,meta387
from wallet_gte_r386_obs_meta_decl_file import check_file386
from wallet_gte_r385_obs_meta_decl import check_decl385,decl385
from wallet_gte_r384_obs_decl_file_meta import check_meta384,meta384
from wallet_gte_r383_obs_meta_decl_file import check_file383
from wallet_gte_r382_obs_meta_decl import check_decl382,decl382
from wallet_gte_r381_obs_decl_file_meta import check_meta381,meta381
from wallet_gte_r380_obs_meta_decl_file import check_file380
from wallet_gte_r379_obs_meta_decl import check_decl379,decl379
from wallet_gte_r378_obs_decl_file_meta import check_meta378,meta378
from wallet_gte_r377_obs_meta_decl_file import check_file377
from wallet_gte_r376_obs_meta_decl import check_decl376,decl376
from wallet_gte_r375_obs_decl_file_meta import check_meta375,meta375
from wallet_gte_r374_obs_decl_file import check_file374
from wallet_gte_r373_file_obs_decl import check_file_decl373,file_decl373
from wallet_gte_r372_meta_decl_file_obs import check_file_obs372,file_obs372
from wallet_gte_r371_obs_meta_decl_file import check_obs_file371
from wallet_gte_r370_obs_meta_decl import check_obs_decl370,obs_decl370
from wallet_gte_r369_obs_decl_file_meta import check_obs_meta369,obs_meta369
from wallet_gte_r368_obs_decl_file import check_obs_decl_file368
from wallet_gte_r367_file_obs_decl import check_obs_decl367,obs_decl367
from wallet_gte_r366_stat_meta_file_obs import check_file_obs366,file_obs366
from wallet_gte_r365_stat_meta_file import check_stat_meta_file
from wallet_gte_r364_stat_meta_decl import check_stat_meta_decl,stat_meta_decl
from wallet_gte_r363_stat_decl_meta import check_stat_decl_meta,stat_decl_meta
from wallet_gte_r362_stat_decl_file import check_stat_decl_file
from wallet_gte_r361_obs_stat_decl import check_stat_decl,stat_decl
from wallet_gte_r360_obs_meta_decl_stat import check_obs_meta_decl_stat,obs_meta_decl_stat
from wallet_gte_r359_obs_meta_decl_file import check_obs_meta_decl_file
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE
from wallet_gte_neutral_sample_labels import VALID
from wallet_gte_review_mode_pin import mode_pin
from wallet_gte_durable_mode_generation import declaration
from wallet_gte_continuity_unavailable import CURRENT
from wallet_gte_current_evidence_class import render_evidence
from wallet_gte_current_receipt import receipt_bytes
from wallet_gte_receipt_manifest_observation import observation_pin,observe
from wallet_gte_receipt_observed_set import record,REQUESTS
from wallet_gte_receipt_report_bytes import check_reports
from wallet_gte_receipt_report_schema_policy import policy
from wallet_gte_receipt_policy_report_envelope import envelope
from wallet_gte_receipt_policy_review_set import review_set
from wallet_gte_receipt_policy_review_metadata import snapshot
from wallet_gte_receipt_policy_review_sample_declaration import declaration as sample_declaration
from wallet_gte_receipt_policy_review_sample_pair import sample_pair
from wallet_gte_receipt_policy_review_sample_declaration import check_declaration
from wallet_gte_receipt_policy_review_sample_output import output_set
from wallet_gte_receipt_policy_review_output_occurrence import occurrence
from wallet_gte_receipt_policy_review_occurrence_set import check_occurrence_set,occurrence_set
from wallet_gte_receipt_policy_review_occurrence_artifact import check_artifact
from wallet_gte_receipt_policy_review_occurrence_file_metadata import check_metadata,sample_metadata
from wallet_gte_receipt_policy_review_occurrence_metadata_declaration import check_metadata_declaration,metadata_declaration
from wallet_gte_receipt_policy_review_occurrence_metadata_read_receipt import check_read_receipt,read_receipt
from wallet_gte_receipt_policy_review_occurrence_read_receipt_artifact import check_read_receipt_artifact
from wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata import check_receipt_metadata,receipt_metadata
from wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata_declaration import check_receipt_metadata_declaration,receipt_metadata_declaration
from wallet_gte_receipt_policy_review_occurrence_read_receipt_declaration_pair import check_declaration_pair,declaration_pair as receipt_declaration_pair
from wallet_gte_receipt_policy_review_occurrence_declaration_pair_artifact import check_declaration_pair_artifact
from wallet_gte_receipt_policy_review_occurrence_declaration_pair_metadata import check_pair_metadata,pair_metadata
from wallet_gte_receipt_policy_review_occurrence_declaration_pair_metadata_declaration import check_pair_metadata_declaration,pair_metadata_declaration
from wallet_gte_receipt_policy_review_occurrence_pair_metadata_declaration_artifact import check_metadata_declaration_artifact
from wallet_gte_receipt_policy_review_occurrence_pair_metadata_declaration_file_metadata import check_declaration_file_metadata,declaration_file_metadata
from wallet_gte_receipt_policy_review_occurrence_pair_metadata_declaration_file_scope import check_file_scope,file_scope
from wallet_gte_receipt_policy_review_occurrence_pair_metadata_declaration_file_scope_artifact import check_scope_artifact
from wallet_gte_receipt_policy_review_occurrence_pair_metadata_declaration_file_scope_metadata import check_scope_metadata,scope_metadata
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest import check_role_manifest,role_manifest
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest_artifact import check_role_manifest_artifact
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest_metadata import check_manifest_metadata,manifest_metadata
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest_metadata_scope import check_manifest_scope,manifest_scope
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest_metadata_scope_artifact import check_manifest_scope_artifact
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest_metadata_scope_file_metadata import check_manifest_scope_metadata,manifest_scope_metadata
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory import check_inventory,inventory_bytes
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_artifact import check_inventory_artifact
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata import check_inventory_metadata,inventory_metadata
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration import check_inventory_declaration,inventory_declaration
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact import check_declaration_artifact
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata import check_declaration_artifact_metadata,declaration_artifact_metadata
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration import check_artifact_metadata_declaration,artifact_metadata_declaration
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact import check_metadata_declaration_file
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata import metadata_snapshot,check_metadata_file_snapshot
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration import snapshot_declaration,check_snapshot_declaration
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact import check_snapshot_declaration_artifact
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata import snapshot_file_metadata,check_snapshot_artifact_metadata
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration import snapshot_artifact_declaration,check_snapshot_artifact_declaration
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact import check_snapshot_artifact_declaration_file
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata import file_metadata,check_declaration_file_metadata
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration import file_metadata_declaration,check_file_metadata_declaration
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact import check_metadata_declaration_artifact
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata import artifact_snapshot,check_metadata_artifact_snapshot
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration import artifact_snapshot_declaration,check_artifact_snapshot_declaration
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact import check_snapshot_declaration_artifact_bytes
from wallet_gte_r348_snapshot_current_metadata import current_metadata,check_current_metadata
from wallet_gte_r349_snapshot_metadata_decl import current_metadata_declaration,check_current_metadata_declaration
from wallet_gte_r350_snapshot_metadata_file import check_metadata_decl_file
from wallet_gte_r351_snapshot_file_meta import file_meta,check_file_meta
from wallet_gte_r352_snapshot_file_meta_decl import file_meta_declaration,check_file_meta_declaration
from wallet_gte_r353_file_meta_decl_artifact import check_meta_decl_artifact
from wallet_gte_r354_meta_decl_artifact_obs import artifact_meta,check_artifact_meta
from wallet_gte_r355_artifact_obs_decl import observation_declaration,check_observation_declaration
from wallet_gte_r356_obs_decl_file import check_obs_decl_file
from wallet_gte_r357_obs_decl_file_meta import obs_file_metadata,check_obs_file_metadata
from wallet_gte_r358_obs_file_meta_decl import obs_file_meta_declaration,check_obs_file_meta_declaration
import os
import json
from test_wallet_gte_sample_artifact_validity import scope
class TestR532(unittest.TestCase):
    def test_obs_file_meta_declaration(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good]; rows,d,r,v=scope(raws)
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture"
            def args(gen,loc):
                dec=declaration(gen,mode_pin(VALID,r,v));path.write_bytes(dec)
                a=(path,gen,sha256(dec).hexdigest(),raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,VALID,VALID,CURRENT,CURRENT,loc)
                pin=sha256(receipt_bytes(render_evidence(*a),gen,a[2],d,loc)).hexdigest()
                raw=encode({"generation":gen,"locale":loc,"receipt_digest":pin})
                return (*a,pin,raw),sha256(raw).hexdigest()
            a,ad=args(2,"en");b,bd=args(1,"th")
            manifest=encode({"fixture-a":ad,"fixture-b":bd}); fixed=sha256(manifest).hexdigest()
            records=[]; raw_reports=[]
            for i,k in enumerate(REQUESTS,1):
                a,_=args(2,"en") if k=="fixture-a" else args(1,"th")
                result=observe(*a,k,k,manifest,fixed,i,observation_pin(fixed,k,i))
                records.append(record(fixed,k,i,result))
                raw_reports.append(encode(result))
            raw=encode(records); pin=sha256(raw).hexdigest()
            policy_raw=encode(policy()); policy_pin=sha256(policy_raw).hexdigest()
            ea=envelope("fixture-review-a",policy_pin,pin,fixed); eb=envelope("fixture-review-b",policy_pin,pin,fixed)
            pa=sha256(ea).hexdigest();pb=sha256(eb).hexdigest()
            pins=[pa,pb]; reviews=review_set(pins); rp=sha256(reviews).hexdigest()
            fa=Path(root)/"review-a";fb=Path(root)/"review-b"
            fa.write_bytes(ea);fb.write_bytes(eb)
            initial=[snapshot(fa.stat()),snapshot(fb.stat())]
            d1=sample_declaration(1,initial,rp);d2=sample_declaration(2,initial,rp)
            p1=sha256(d1).hexdigest();p2=sha256(d2).hexdigest()
            ds=[d1,d2];ps=[p1,p2];pair=sample_pair(ps,rp);pp=sha256(pair).hexdigest()
            base=(records,raw,pin,fixed,raw_reports,policy_raw,policy_pin,[fa,fb],pins,reviews,rp)
            o1=check_declaration(*base,initial,1,1,d1,p1);o2=check_declaration(*base,initial,2,2,d2,p2)
            b1,b2=encode(o1),encode(o2)
            self.assertEqual(b1,b2)
            output=output_set(ps,pp,sha256(b1).hexdigest()); op=sha256(output).hexdigest()
            c1=occurrence(1,p1,pp,op,b1);c2=occurrence(2,p2,pp,op,b2)
            q1=sha256(c1).hexdigest();q2=sha256(c2).hexdigest()
            cps=[q1,q2]; cset=occurrence_set(cps,pp,op); cs=sha256(cset).hexdigest()
            artifact=Path(root)/"occurrence-set.fixture"
            artifact.write_bytes(cset)
            m=sample_metadata(artifact)
            rawdecl=metadata_declaration(m,cs,"fixture-occurrence-set")
            dp=sha256(rawdecl).hexdigest()
            args=(*base,[initial,initial],ds,ps,pair,pp,output,op,[b1,b2],[c1,c2],cps,cset,cs)
            current=check_metadata_declaration(artifact,m,cs,rawdecl,dp,*args)
            self.assertTrue(current["synthetic_metadata_declaration_match"])
            rd=sha256(encode(current)).hexdigest()
            receipt=read_receipt(dp,cs,rd)
            receipt_pin=sha256(receipt).hexdigest()
            receipt_path=Path(root)/"read-receipt.fixture"
            receipt_path.write_bytes(receipt)
            rm=receipt_metadata(receipt_path)
            self.assertNotEqual(rm[2],m[2])
            receipt_decl=receipt_metadata_declaration(rm,receipt_pin,dp,"fixture-read-receipt")
            rdp=sha256(receipt_decl).hexdigest()
            rawpair=receipt_declaration_pair(dp,rdp); pairpin=sha256(rawpair).hexdigest()
            pair_path=Path(root)/"declaration-pair.fixture"
            pair_path.write_bytes(rawpair)
            pm=pair_metadata(pair_path)
            pd=pair_metadata_declaration(pm,pairpin,"fixture-declaration-pair"); pdp=sha256(pd).hexdigest()
            decl_path=Path(root)/"pair-metadata-declaration.fixture"
            decl_path.write_bytes(pd)
            dm=declaration_file_metadata(decl_path)
            fs=file_scope(dm,pdp,"fixture-pair-metadata-declaration"); fp=sha256(fs).hexdigest()
            scope_path=Path(root)/"pair-declaration-file-scope.fixture"
            scope_path.write_bytes(fs)
            sm=scope_metadata(scope_path)
            roles=[m,rm,pm,dm,sm]
            rawroles=role_manifest(roles); rolespin=sha256(rawroles).hexdigest()
            manifest_path=Path(root)/"five-role-manifest.fixture"
            manifest_path.write_bytes(rawroles)
            mm=manifest_metadata(manifest_path)
            ms=manifest_scope(mm,rolespin,"fixture-five-role-manifest"); mp=sha256(ms).hexdigest()
            ms_path=Path(root)/"manifest-metadata-scope.fixture"
            ms_path.write_bytes(ms)
            msm=manifest_scope_metadata(ms_path)
            seven=[*roles,mm,msm]
            inv=inventory_bytes(seven); ip=sha256(inv).hexdigest()
            path=Path(root)/"seven-role-inventory.fixture"
            path.write_bytes(inv)
            im=inventory_metadata(path)
            idec=inventory_declaration(im,ip,"fixture-seven-role-inventory"); idp=sha256(idec).hexdigest()
            artifact_decl=Path(root)/"inventory-metadata-declaration.fixture"
            artifact_decl.write_bytes(idec)
            adm=declaration_artifact_metadata(artifact_decl)
            md=artifact_metadata_declaration(adm,idp,"fixture-inventory-metadata-declaration");mpin=sha256(md).hexdigest()
            metadata_file=Path(root)/"inventory-artifact-metadata-declaration.fixture"
            metadata_file.write_bytes(md)
            actual=metadata_snapshot(metadata_file)
            sd=snapshot_declaration(actual,mpin,"fixture-inventory-artifact-metadata-declaration");sp=sha256(sd).hexdigest()
            snapshot_file=Path(root)/"inventory-snapshot-declaration.fixture"
            snapshot_file.write_bytes(sd)
            smeta=snapshot_file_metadata(snapshot_file)
            sad=snapshot_artifact_declaration(smeta,sp,"fixture-inventory-snapshot-declaration");sap=sha256(sad).hexdigest()
            declaration_file=Path(root)/"snapshot-artifact-metadata-declaration.fixture"
            declaration_file.write_bytes(sad)
            dm2=file_metadata(declaration_file)
            fm=file_metadata_declaration(dm2,sap,"fixture-snapshot-artifact-metadata-declaration");fmp=sha256(fm).hexdigest()
            fm_file=Path(root)/"file-metadata-declaration.fixture"
            fm_file.write_bytes(fm)
            last=artifact_snapshot(fm_file)
            lastd=artifact_snapshot_declaration(last,fmp,"fixture-file-metadata-declaration");lastpin=sha256(lastd).hexdigest()
            last_file=Path(root)/"metadata-artifact-snapshot-declaration.fixture"
            last_file.write_bytes(lastd)
            current=current_metadata(last_file)
            cd=current_metadata_declaration(current,lastpin,"fixture-metadata-artifact-snapshot-declaration");cdp=sha256(cd).hexdigest()
            current_file=Path(root)/"current-snapshot-metadata-declaration.fixture"
            current_file.write_bytes(cd)
            fm3=file_meta(current_file)
            fmd=file_meta_declaration(fm3,cdp,"fixture-current-snapshot-metadata-declaration");fmdp=sha256(fmd).hexdigest()
            fmdfile=Path(root)/"snapshot-file-meta-declaration.fixture"
            fmdfile.write_bytes(fmd)
            fmdobs=artifact_meta(fmdfile)
            od=observation_declaration(fmdobs,fmdp,"fixture-snapshot-file-meta-declaration");odp=sha256(od).hexdigest()
            odfile=Path(root)/"artifact-observation-declaration.fixture"
            odfile.write_bytes(od)
            odmeta=obs_file_metadata(odfile)
            omd=obs_file_meta_declaration(odmeta,odp,"fixture-artifact-observation-declaration");omdp=sha256(omd).hexdigest()
            where=Path(root)/"observation-file-meta-declaration.fixture"
            where.write_bytes(omd)
            stats=obs_meta_decl_stat(where)
            dec361=stat_decl(stats,omdp,"fixture-observation-meta-declaration-file");pin361=sha256(dec361).hexdigest()
            file362=Path(root)/"observation-stat-declaration.fixture"
            file362.write_bytes(dec361)
            stat363=stat_decl_meta(file362)
            dec364=stat_meta_decl(stat363,pin361,"fixture-observation-stat-declaration-file");pin364=sha256(dec364).hexdigest()
            file365=Path(root)/"stat-metadata-declaration.fixture"
            file365.write_bytes(dec364)
            stat366=file_obs366(file365)
            dec367=obs_decl367(stat366,pin364,"fixture-stat-metadata-declaration-file");pin367=sha256(dec367).hexdigest()
            file368=Path(root)/"file-observation-declaration.fixture"
            file368.write_bytes(dec367)
            stat369=obs_meta369(file368)
            dec370=obs_decl370(stat369,pin367,"fixture-file-observation-declaration");pin370=sha256(dec370).hexdigest()
            file371=Path(root)/"obs-file-metadata-declaration.fixture"
            file371.write_bytes(dec370)
            stat372=file_obs372(file371)
            dec373=file_decl373(stat372,pin370,"fixture-obs-file-metadata-declaration");pin373=sha256(dec373).hexdigest()
            file374=Path(root)/"metadata-file-observation-declaration.fixture"
            file374.write_bytes(dec373)
            stat375=meta375(file374)
            dec376=decl376(stat375,pin373,"fixture-metadata-file-observation-declaration");pin376=sha256(dec376).hexdigest()
            file377=Path(root)/"observation-file-metadata-declaration.fixture"
            file377.write_bytes(dec376)
            stat378=meta378(file377)
            dec379=decl379(stat378,pin376,"fixture-observation-file-metadata-declaration");pin379=sha256(dec379).hexdigest()
            file380=Path(root)/"observation-artifact-metadata-declaration.fixture"
            file380.write_bytes(dec379)
            stat381=meta381(file380)
            dec382=decl382(stat381,pin379,"fictional-independent-observation-declaration-file-stat")
            pin382=sha256(dec382).hexdigest()
            file383=Path(root)/"observation-file-stat-declaration.fixture"
            file383.write_bytes(dec382)
            stat384=meta384(file383)
            dec385=decl385(stat384,pin382,"fictional-independent-observation-stat-declaration-file-meta")
            pin385=sha256(dec385).hexdigest()
            file386=Path(root)/"observation-stat-metadata-declaration.fixture"
            file386.write_bytes(dec385)
            stat387=meta387(file386)
            dec388=decl388(stat387,pin385,"fictional-independent-observation-metadata-declaration-stat")
            pin388=sha256(dec388).hexdigest()
            file389=Path(root)/"observation-stat-meta-declaration.fixture"
            file389.write_bytes(dec388)
            stat390=meta390(file389)
            dec391=decl391(stat390,pin388,"fictional-independent-observation-metadata-declaration-artifact-stat")
            pin391=sha256(dec391).hexdigest()
            file392=Path(root)/"observation-metadata-artifact-declaration.fixture"
            file392.write_bytes(dec391)
            stat393=meta393(file392)
            dec394=decl394(stat393,pin391,"fictional-independent-observation-metadata-artifact-declaration-stat")
            pin394=sha256(dec394).hexdigest()
            file395=Path(root)/"observation-meta-artifact-stat-declaration.fixture"
            file395.write_bytes(dec394)
            stat396=meta396(file395)
            dec397=decl397(stat396,pin394,"fictional-independent-observation-metadata-artifact-declaration-stat-v397")
            pin397=sha256(dec397).hexdigest()
            file398=Path(root)/"observation-meta-stat-declaration-v398.fixture"
            file398.write_bytes(dec397)
            stat399=meta399(file398)
            dec400=decl400(stat399,pin397,"fictional-independent-observation-metadata-artifact-declaration-stat-v400")
            pin400=sha256(dec400).hexdigest()
            file401=Path(root)/"observation-meta-stat-declaration-v401.fixture"
            file401.write_bytes(dec400)
            stat402=meta402(file401)
            dec403=decl403(stat402,pin400,"fictional-independent-observation-metadata-artifact-declaration-stat-v403")
            pin403=sha256(dec403).hexdigest()
            file404=Path(root)/"observation-meta-stat-declaration-v404.fixture"
            file404.write_bytes(dec403)
            stat405=meta405(file404)
            dec406=decl406(stat405,pin403,"fictional-independent-observation-metadata-artifact-declaration-stat-v406")
            pin406=sha256(dec406).hexdigest()
            file407=Path(root)/"observation-meta-stat-declaration-v407.fixture"
            file407.write_bytes(dec406)
            stat408=meta408(file407)
            dec409=decl409(stat408,pin406,"fictional-independent-observation-metadata-artifact-declaration-stat-v409")
            pin409=sha256(dec409).hexdigest()
            file410=Path(root)/"observation-meta-stat-declaration-v410.fixture"
            file410.write_bytes(dec409)
            stat411=meta411(file410)
            file412=Path(root)/"observation-stat-capsule-v412.fixture"
            dec412=capsule412(stat411)
            pin412=sha256(dec412).hexdigest()
            file412.write_bytes(dec412)
            stat413=meta413(file412)
            dec414=decl414(stat413,pin412,"fictional-independent-capsule-stat-declaration")
            pin414=sha256(dec414).hexdigest()
            file415=Path(root)/"capsule-stat-declaration-v415.fixture"
            file415.write_bytes(dec414)
            stat416=meta416(file415)
            dec417=decl417(stat416,pin414,"fictional-independent-capsule-stat-declaration")
            pin417=sha256(dec417).hexdigest()
            file418=Path(root)/"capsule-stat-declaration-v418.fixture"
            file418.write_bytes(dec417)
            stat419=meta419(file418)
            dec420=decl420(stat419,pin417,"fictional-independent-capsule-stat-declaration")
            pin420=sha256(dec420).hexdigest()
            file421=Path(root)/"capsule-stat-declaration-v421.fixture"
            file421.write_bytes(dec420)
            stat422=meta422(file421)
            dec423=decl423(stat422,pin420,"fictional-independent-capsule-stat-declaration")
            pin423=sha256(dec423).hexdigest()
            file424=Path(root)/"capsule-stat-declaration-v424.fixture"
            file424.write_bytes(dec423)
            stat425=meta425(file424)
            dec426=decl426(stat425,pin423,"fictional-independent-capsule-stat-declaration")
            pin426=sha256(dec426).hexdigest()
            file427=Path(root)/"capsule-stat-declaration-v427.fixture"
            file427.write_bytes(dec426)
            stat428=meta428(file427)
            dec429=decl429(stat428,pin426,"fictional-independent-capsule-stat-declaration")
            pin429=sha256(dec429).hexdigest()
            file430=Path(root)/"capsule-stat-declaration-v430.fixture"
            file430.write_bytes(dec429)
            stat431=meta431(file430)
            dec432=decl432(stat431,pin429,"fictional-independent-capsule-stat-declaration")
            pin432=sha256(dec432).hexdigest()
            file433=Path(root)/"capsule-stat-declaration-v433.fixture"
            file433.write_bytes(dec432)
            stat434=meta434(file433)
            dec435=decl435(stat434,pin432,"fictional-independent-capsule-stat-declaration")
            pin435=sha256(dec435).hexdigest()
            file436=Path(root)/"capsule-stat-declaration-v436.fixture"
            file436.write_bytes(dec435)
            stat437=meta437(file436)
            dec438=decl438(stat437,pin435,"fictional-independent-capsule-stat-declaration")
            pin438=sha256(dec438).hexdigest()
            file439=Path(root)/"capsule-stat-declaration-v439.fixture"
            file439.write_bytes(dec438)
            stat440=meta440(file439)
            dec441=decl441(stat440,pin438,"fictional-independent-capsule-stat-declaration")
            pin441=sha256(dec441).hexdigest()
            file442=Path(root)/"capsule-stat-declaration-v442.fixture"
            file442.write_bytes(dec441)
            stat443=meta443(file442)
            dec444=decl444(stat443,pin441,"fictional-independent-capsule-stat-declaration")
            pin444=sha256(dec444).hexdigest()
            file445=Path(root)/"capsule-stat-declaration-v445.fixture"
            file445.write_bytes(dec444)
            stat446=meta446(file445)
            dec447=decl447(stat446,pin444,"fictional-independent-capsule-stat-declaration")
            pin447=sha256(dec447).hexdigest()
            file448=Path(root)/"capsule-stat-declaration-v448.fixture"
            file448.write_bytes(dec447)
            stat449=meta449(file448)
            dec450=decl450(stat449,pin447,"fictional-independent-capsule-stat-declaration")
            pin450=sha256(dec450).hexdigest()
            file451=Path(root)/"capsule-stat-declaration-v451.fixture"
            file451.write_bytes(dec450)
            stat452=meta452(file451)
            dec453=decl453(stat452,pin450,"fictional-independent-capsule-stat-declaration")
            pin453=sha256(dec453).hexdigest()
            file454=Path(root)/"capsule-stat-declaration-v454.fixture"
            file454.write_bytes(dec453)
            stat455=meta455(file454)
            dec456=decl456(stat455,pin453,"fictional-independent-capsule-stat-declaration")
            pin456=sha256(dec456).hexdigest()
            file457=Path(root)/"capsule-stat-declaration-v457.fixture"
            file457.write_bytes(dec456)
            stat458=meta458(file457)
            dec459=decl459(stat458,pin456,"fictional-independent-capsule-stat-declaration")
            pin459=sha256(dec459).hexdigest()
            file460=Path(root)/"capsule-stat-declaration-v460.fixture"
            file460.write_bytes(dec459)
            stat461=meta461(file460)
            dec462=decl462(stat461,pin459,"fictional-independent-capsule-stat-declaration")
            pin462=sha256(dec462).hexdigest()
            file463=Path(root)/"capsule-stat-declaration-v463.fixture"
            file463.write_bytes(dec462)
            stat464=meta464(file463)
            dec465=decl465(stat464,pin462,"fictional-independent-capsule-stat-declaration")
            pin465=sha256(dec465).hexdigest()
            file466=Path(root)/"capsule-stat-declaration-v466.fixture"
            file466.write_bytes(dec465)
            stat467=meta467(file466)
            dec468=decl468(stat467,pin465,"fictional-independent-capsule-stat-declaration")
            pin468=sha256(dec468).hexdigest()
            file469=Path(root)/"capsule-stat-declaration-v469.fixture"
            file469.write_bytes(dec468)
            stat470=meta470(file469)
            dec471=decl471(stat470,pin468,"fictional-independent-capsule-stat-declaration")
            pin471=sha256(dec471).hexdigest()
            file472=Path(root)/"capsule-stat-declaration-v472.fixture"
            file472.write_bytes(dec471)
            stat473=meta473(file472)
            dec474=decl474(stat473,pin471,"fictional-independent-capsule-stat-declaration")
            pin474=sha256(dec474).hexdigest()
            file475=Path(root)/"capsule-stat-declaration-v475.fixture"
            file475.write_bytes(dec474)
            stat476=meta476(file475)
            dec477=decl477(stat476,pin474,"fictional-independent-capsule-stat-declaration")
            pin477=sha256(dec477).hexdigest()
            file478=Path(root)/"capsule-stat-declaration-v478.fixture"
            file478.write_bytes(dec477)
            stat479=meta479(file478)
            dec480=decl480(stat479,pin477,"fictional-independent-capsule-stat-declaration")
            pin480=sha256(dec480).hexdigest()
            file481=Path(root)/"capsule-stat-declaration-v481.fixture"
            file481.write_bytes(dec480)
            stat482=meta482(file481)
            dec483=decl483(stat482,pin480,"fictional-independent-capsule-stat-declaration")
            pin483=sha256(dec483).hexdigest()
            file484=Path(root)/"capsule-stat-declaration-v484.fixture"
            file484.write_bytes(dec483)
            stat485=meta485(file484)
            dec486=decl486(stat485,pin483,"fictional-independent-capsule-stat-declaration")
            pin486=sha256(dec486).hexdigest()
            file487=Path(root)/"capsule-stat-declaration-v487.fixture"
            file487.write_bytes(dec486)
            stat488=meta488(file487)
            dec489=decl489(stat488,pin486,"fictional-independent-capsule-stat-declaration")
            pin489=sha256(dec489).hexdigest()
            file490=Path(root)/"capsule-stat-declaration-v490.fixture"
            file490.write_bytes(dec489)
            stat491=meta491(file490)
            dec492=decl492(stat491,pin489,"fictional-independent-capsule-stat-declaration")
            pin492=sha256(dec492).hexdigest()
            file493=Path(root)/"capsule-stat-declaration-v493.fixture"
            file493.write_bytes(dec492)
            stat494=meta494(file493)
            dec495=decl495(stat494,pin492,"fictional-independent-capsule-stat-declaration")
            pin495=sha256(dec495).hexdigest()
            file496=Path(root)/"capsule-stat-declaration-v496.fixture"
            file496.write_bytes(dec495)
            stat497=meta497(file496)
            dec498=decl498(stat497,pin495,"fictional-independent-capsule-stat-declaration")
            pin498=sha256(dec498).hexdigest()
            file499=Path(root)/"capsule-stat-declaration-v499.fixture"
            file499.write_bytes(dec498)
            stat500=meta500(file499)
            dec501=decl501(stat500,pin498,"fictional-independent-capsule-stat-declaration")
            pin501=sha256(dec501).hexdigest()
            file502=Path(root)/"capsule-stat-declaration-v502.fixture"
            file502.write_bytes(dec501)
            stat503=meta503(file502)
            dec504=decl504(stat503,pin501,"fictional-independent-capsule-stat-declaration")
            pin504=sha256(dec504).hexdigest()
            file505=Path(root)/"capsule-stat-declaration-v505.fixture"
            file505.write_bytes(dec504)
            stat506=meta506(file505)
            dec507=decl507(stat506,pin504,"fictional-independent-capsule-stat-declaration")
            pin507=sha256(dec507).hexdigest()
            file508=Path(root)/"capsule-stat-declaration-v508.fixture"
            file508.write_bytes(dec507)
            stat509=meta509(file508)
            dec510=decl510(stat509,pin507,"fictional-independent-capsule-stat-declaration")
            pin510=sha256(dec510).hexdigest()
            file511=Path(root)/"capsule-stat-declaration-v511.fixture"
            file511.write_bytes(dec510)
            stat512=meta512(file511)
            dec513=decl513(stat512,pin510,"fictional-independent-capsule-stat-declaration")
            pin513=sha256(dec513).hexdigest()
            file514=Path(root)/"capsule-stat-declaration-v514.fixture"
            file514.write_bytes(dec513)
            stat515=meta515(file514)
            dec516=decl516(stat515,pin513,"fictional-independent-capsule-stat-declaration")
            pin516=sha256(dec516).hexdigest()
            file517=Path(root)/"capsule-stat-declaration-v517.fixture"
            file517.write_bytes(dec516)
            stat518=meta518(file517)
            dec519=decl519(stat518,pin516,"fictional-independent-capsule-stat-declaration")
            pin519=sha256(dec519).hexdigest()
            file520=Path(root)/"capsule-stat-declaration-v520.fixture"
            file520.write_bytes(dec519)
            stat521=meta521(file520)
            dec522=decl522(stat521,pin519,"fictional-independent-capsule-stat-declaration")
            pin522=sha256(dec522).hexdigest()
            file523=Path(root)/"capsule-stat-declaration-v523.fixture"
            file523.write_bytes(dec522)
            stat524=meta524(file523)
            dec525=decl525(stat524,pin522,"fictional-independent-capsule-stat-declaration")
            pin525=sha256(dec525).hexdigest()
            file526=Path(root)/"capsule-stat-declaration-v526.fixture"
            file526.write_bytes(dec525)
            stat527=meta527(file526)
            dec528=decl528(stat527,pin525,"fictional-independent-capsule-stat-declaration")
            pin528=sha256(dec528).hexdigest()
            file529=Path(root)/"capsule-stat-declaration-v529.fixture"
            file529.write_bytes(dec528)
            stat530=meta530(file529)
            dec531=decl531(stat530,pin528,"fictional-independent-capsule-stat-declaration")
            pin531=sha256(dec531).hexdigest()
            file532=Path(root)/"capsule-stat-declaration-v532.fixture"
            def run(meta=odmeta,raw=omd,pin=omdp,observation_meta_pin=odp,obs_file_pin=fmdp,filemeta_pin=cdp,current_file_pin=lastpin,last_file_pin=fmp,file_pin=sap,current_pin=sp,decl_pin=mpin,artifact_pin=idp,location=where,expected=stats,decl=dec361,declpin=pin361,expected_file_pin=omdp,artifact362=file362,meta363=stat363,decl364=dec364,dp364=pin364,fp364=pin361,artifact365=file365,meta366=stat366,decl367=dec367,dp367=pin367,fp367=pin364,artifact368=file368,meta369=stat369,decl370=dec370,dp370=pin370,fp370=pin367,artifact371=file371,meta372=stat372,decl373=dec373,dp373=pin373,fp373=pin370,artifact374=file374,expected375=stat375,decl376_bytes=dec376,dp376=pin376,fp376=pin373,artifact377=file377,expected378=stat378,decl379_bytes=dec379,dp379=pin379,fp379=pin376,artifact380=file380,expected381=stat381,decl382_bytes=dec382,dp382=pin382,fp382=pin379,artifact383=file383,expected384=stat384,decl385_bytes=dec385,dp385=pin385,fp385=pin382,artifact386=file386,expected387=stat387,decl388_bytes=dec388,dp388=pin388,fp388=pin385,artifact389=file389,expected390=stat390,decl391_bytes=dec391,dp391=pin391,fp391=pin388,artifact392=file392,expected393=stat393,decl394_bytes=dec394,dp394=pin394,fp394=pin391,artifact395=file395,expected396=stat396,decl397_bytes=dec397,dp397=pin397,fp397=pin394,artifact398=file398,expected399=stat399,decl400_bytes=dec400,dp400=pin400,fp400=pin397,artifact401=file401,expected402=stat402,decl403_bytes=dec403,dp403=pin403,fp403=pin400,artifact404=file404,expected405=stat405,decl406_bytes=dec406,dp406=pin406,fp406=pin403,artifact407=file407,expected408=stat408,decl409_bytes=dec409,dp409=pin409,fp409=pin406,artifact410=file410,expected411=stat411,artifact412=file412,raw412=dec412,dp412=pin412,expected413=stat413,decl414_bytes=dec414,dp414=pin414,fp414=pin412,artifact415=file415,expected416=stat416,decl417_bytes=dec417,dp417=pin417,fp417=pin414,artifact418=file418,expected419=stat419,decl420_bytes=dec420,dp420=pin420,fp420=pin417,artifact421=file421,expected422=stat422,decl423_bytes=dec423,dp423=pin423,fp423=pin420,artifact424=file424,expected425=stat425,decl426_bytes=dec426,dp426=pin426,fp426=pin423,artifact427=file427,expected428=stat428,decl429_bytes=dec429,dp429=pin429,fp429=pin426,artifact430=file430,expected431=stat431,decl432_bytes=dec432,dp432=pin432,fp432=pin429,artifact433=file433,expected434=stat434,decl435_bytes=dec435,dp435=pin435,fp435=pin432,artifact436=file436,expected437=stat437,decl438_bytes=dec438,dp438=pin438,fp438=pin435,artifact439=file439,expected440=stat440,decl441_bytes=dec441,dp441=pin441,fp441=pin438,artifact442=file442,expected443=stat443,decl444_bytes=dec444,dp444=pin444,fp444=pin441,artifact445=file445,expected446=stat446,decl447_bytes=dec447,dp447=pin447,fp447=pin444,artifact448=file448,expected449=stat449,decl450_bytes=dec450,dp450=pin450,fp450=pin447,artifact451=file451,expected452=stat452,decl453_bytes=dec453,dp453=pin453,fp453=pin450,artifact454=file454,expected455=stat455,decl456_bytes=dec456,dp456=pin456,fp456=pin453,artifact457=file457,expected458=stat458,decl459_bytes=dec459,dp459=pin459,fp459=pin456,artifact460=file460,expected461=stat461,decl462_bytes=dec462,dp462=pin462,fp462=pin459,artifact463=file463,expected464=stat464,decl465_bytes=dec465,dp465=pin465,fp465=pin462,artifact466=file466,expected467=stat467,decl468_bytes=dec468,dp468=pin468,fp468=pin465,artifact469=file469,expected470=stat470,fp471=pin468,decl471_bytes=dec471,dp471=pin471,artifact472=file472,expected473=stat473,fp474=pin471,decl474_bytes=dec474,dp474=pin474,artifact475=file475,expected476=stat476,fp477=pin474,decl477_bytes=dec477,dp477=pin477,artifact478=file478,expected479=stat479,fp480=pin477,decl480_bytes=dec480,dp480=pin480,artifact481=file481,expected482=stat482,fp483=pin480,decl483_bytes=dec483,dp483=pin483,artifact484=file484,expected485=stat485,fp486=pin483,decl486_bytes=dec486,dp486=pin486,artifact487=file487,expected488=stat488,fp489=pin486,decl489_bytes=dec489,dp489=pin489,artifact490=file490,expected491=stat491,fp492=pin489,decl492_bytes=dec492,dp492=pin492,artifact493=file493,expected494=stat494,fp495=pin492,decl495_bytes=dec495,dp495=pin495,artifact496=file496,expected497=stat497,fp498=pin495,decl498_bytes=dec498,dp498=pin498,artifact499=file499,expected500=stat500,fp501=pin498,decl501_bytes=dec501,dp501=pin501,artifact502=file502,expected503=stat503,fp504=pin501,decl504_bytes=dec504,dp504=pin504,artifact505=file505,expected506=stat506,fp507=pin504,decl507_bytes=dec507,dp507=pin507,artifact508=file508,expected509=stat509,fp510=pin507,decl510_bytes=dec510,dp510=pin510,artifact511=file511,expected512=stat512,fp513=pin510,decl513_bytes=dec513,dp513=pin513,artifact514=file514,expected515=stat515,fp516=pin513,decl516_bytes=dec516,dp516=pin516,artifact517=file517,expected518=stat518,fp519=pin516,decl519_bytes=dec519,dp519=pin519,artifact520=file520,expected521=stat521,fp522=pin519,decl522_bytes=dec522,dp522=pin522,artifact523=file523,expected524=stat524,fp525=pin522,decl525_bytes=dec525,dp525=pin525,artifact526=file526,expected527=stat527,fp528=pin525,decl528_bytes=dec528,dp528=pin528,artifact529=file529,expected530=stat530,fp531=pin528,decl531_bytes=dec531,dp531=pin531,artifact532=file532):
                return check_file532(artifact532,artifact529,expected530,fp531,decl531_bytes,dp531,artifact526,expected527,fp528,decl528_bytes,dp528,artifact523,expected524,fp525,decl525_bytes,dp525,artifact520,expected521,fp522,decl522_bytes,dp522,artifact517,expected518,fp519,decl519_bytes,dp519,artifact514,expected515,fp516,decl516_bytes,dp516,artifact511,expected512,fp513,decl513_bytes,dp513,artifact508,expected509,fp510,decl510_bytes,dp510,artifact505,expected506,fp507,decl507_bytes,dp507,artifact502,expected503,fp504,decl504_bytes,dp504,artifact499,expected500,fp501,decl501_bytes,dp501,artifact496,expected497,fp498,decl498_bytes,dp498,artifact493,expected494,fp495,decl495_bytes,dp495,artifact490,expected491,fp492,decl492_bytes,dp492,artifact487,expected488,fp489,decl489_bytes,dp489,artifact484,expected485,fp486,decl486_bytes,dp486,artifact481,expected482,fp483,decl483_bytes,dp483,artifact478,expected479,fp480,decl480_bytes,dp480,artifact475,expected476,fp477,decl477_bytes,dp477,artifact472,expected473,fp474,decl474_bytes,dp474,artifact469,expected470,fp471,decl471_bytes,dp471,artifact466,expected467,fp468,decl468_bytes,dp468,artifact463,expected464,fp465,decl465_bytes,dp465,artifact460,expected461,fp462,decl462_bytes,dp462,artifact457,expected458,fp459,decl459_bytes,dp459,artifact454,expected455,fp456,decl456_bytes,dp456,artifact451,expected452,fp453,decl453_bytes,dp453,artifact448,expected449,fp450,decl450_bytes,dp450,artifact445,expected446,fp447,decl447_bytes,dp447,artifact442,expected443,fp444,decl444_bytes,dp444,artifact439,expected440,fp441,decl441_bytes,dp441,artifact436,expected437,fp438,decl438_bytes,dp438,artifact433,expected434,fp435,decl435_bytes,dp435,artifact430,expected431,fp432,decl432_bytes,dp432,artifact427,expected428,fp429,decl429_bytes,dp429,artifact424,expected425,fp426,decl426_bytes,dp426,artifact421,expected422,fp423,decl423_bytes,dp423,artifact418,expected419,fp420,decl420_bytes,dp420,artifact415,expected416,fp417,decl417_bytes,dp417,artifact412,expected413,fp414,decl414_bytes,dp414,artifact410,expected411,raw412,dp412,artifact407,expected408,fp409,decl409_bytes,dp409,artifact404,expected405,fp406,decl406_bytes,dp406,artifact401,expected402,fp403,decl403_bytes,dp403,artifact398,expected399,fp400,decl400_bytes,dp400,artifact395,expected396,fp397,decl397_bytes,dp397,artifact392,expected393,fp394,decl394_bytes,dp394,artifact389,expected390,fp391,decl391_bytes,dp391,artifact386,expected387,fp388,decl388_bytes,dp388,artifact383,expected384,fp385,decl385_bytes,dp385,artifact380,expected381,fp382,decl382_bytes,dp382,artifact377,expected378,fp379,decl379_bytes,dp379,artifact374,expected375,fp376,decl376_bytes,dp376,artifact371,meta372,fp373,decl373,dp373,artifact368,meta369,fp370,decl370,dp370,artifact365,meta366,fp367,decl367,dp367,artifact362,meta363,fp364,decl364,dp364,location,expected,expected_file_pin,decl,declpin,odfile,meta,observation_meta_pin,raw,pin,fmdfile,fmdobs,obs_file_pin,od,odp,current_file,fm3,filemeta_pin,fmd,fmdp,last_file,current,current_file_pin,cd,cdp,fm_file,last,last_file_pin,lastd,lastpin,declaration_file,dm2,file_pin,fm,fmp,snapshot_file,smeta,current_pin,sad,sap,metadata_file,actual,decl_pin,sd,sp,artifact_decl,adm,artifact_pin,md,mpin,path,im,ip,idec,idp,seven,inv,ip,ms_path,mp,manifest_path,mm,rolespin,ms,mp,roles,rawroles,rolespin,scope_path,fp,decl_path,dm,pdp,fs,fp,pair_path,pm,pairpin,pd,pdp,receipt_path,rm,receipt_pin,dp,receipt_decl,rdp,rawpair,pairpin,artifact,m,cs,rawdecl,dp,receipt,receipt_pin,*args)
            self.assertFalse(run()["declared_observed_set_match"])
            file532.write_bytes(dec531)
            first=run()
            self.assertTrue(first["synthetic_file532_match"])
            self.assertFalse(first["continuity_verified"])
            for bad in (dec531+b" ",b"x"*1025):
                file532.write_bytes(bad)
                self.assertFalse(run()["declared_observed_set_match"])
                self.assertFalse(run(decl531_bytes=bad,dp531=sha256(bad).hexdigest())["declared_observed_set_match"])
            file532.write_bytes(dec531)
            wrong532=Path(root)/"other532.fixture";wrong532.write_bytes(dec531)
            self.assertFalse(run(artifact532=wrong532)["declared_observed_set_match"])
            self.assertEqual(run(),first)
