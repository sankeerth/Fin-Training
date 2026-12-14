import copy,json,unittest
from checks import loads,memory,validate_response,forecast_submission
from prepare import schema

class DailyChecks(unittest.TestCase):
 def setUp(self):
  self.req={'case_id':'B06-U20261103','origin_case_id':'B06','previous_assessment_id':'B06','reference_session':'2026-11-03','cutoff_exclusive':'2026-11-04T00:00:00-05:00','prior_history_ids':['B06']}
  prior={'conditions':[{'name':'above105','state':'forming','trigger':'close>105','invalidation':'close<95','review_or_expiry':'daily'}],'forecasts':[{'horizon_sessions':1,'status':'estimated','p_up':.5,'q10':-.1,'q50':0,'q90':.1}]}
  self.mem=memory(self.req,{'B06':{'reference_session':'2026-11-02','raw_output':json.dumps(prior)}})
  self.packet={'rows':[['2026-11-02',100,101,99,100,10],['2026-11-03',100,102,99,101,10]]}
  self.answer={'analysis_markdown':'Still below105; update only from admitted rows','data_status':'partial','time_integrity':'unverified','reference':{'session':'2026-11-03','close':101,'price_basis':'split_neutral_price_ex_dividends'},'sources':[],'calculations':[],'conditions':[],'forecasts':[{'horizon_sessions':h,'status':'estimated','p_up':.5,'q10':-.1,'q50':0,'q90':.1} for h in(1,5)],'limitations':['synthetic'],'update':{'assessment_id':'B06-U20261103','prior_assessment_id':'B06','as_of_session':'2026-11-03','thesis_action':'retain','change_reason':'triggerunmet','prior_conditions':[{'prior_condition_id':'B06:C1','prior_condition_name':'above105','prior_stated_state':'forming','trigger_assessment':'not_met','first_knowable_at':None,'current_action':'retain','evidence':'close101','reason':'below105'}],'prior_forecast_review':[{'prior_assessment_id':'B06','horizon_sessions':1,'state':'matured','reference_session':'2026-11-02','target_session':'2026-11-03','realized_return_decimal':.01,'evidence':'100to101'}]}}
 def check(self,d):return validate_response(json.dumps(d),self.req,self.packet,self.mem,schema())
 def test_valid_and_unchanged_prior_raw(self):
  self.check(self.answer);self.assertEqual(self.mem['quoted_assessments'][0]['raw_output'],json.dumps({'conditions':[{'name':'above105','state':'forming','trigger':'close>105','invalidation':'close<95','review_or_expiry':'daily'}],'forecasts':[{'horizon_sessions':1,'status':'estimated','p_up':.5,'q10':-.1,'q50':0,'q90':.1}]}))
 def test_missing_prior_output_not_fabricated(self):
  m=memory(self.req,{'B06':{'reference_session':'2026-11-02','raw_output':None}})
  self.assertIsNone(m['quoted_assessments'][0]['raw_output']);self.assertEqual(m['forecast_ledger'],[]);self.assertFalse(m['history_receipts'][0]['parsed_for_memory_only'])
 def test_wrapper_and_duplicate_keys_rejected(self):
  with self.assertRaises(ValueError):validate_response('Here '+json.dumps(self.answer),self.req,self.packet,self.mem,schema())
  with self.assertRaises(ValueError):loads('{"x":1,"x":2}')
 def test_cross_origin_history_rejected(self):
  r=copy.deepcopy(self.req);r['prior_history_ids']=['B13']
  with self.assertRaises(ValueError):memory(r,{'B13':{'reference_session':'2026-11-02','raw_output':'{}'}})
 def test_condition_omission_and_rewrite_rejected(self):
  d=copy.deepcopy(self.answer);d['update']['prior_conditions']=[]
  with self.assertRaises(ValueError):self.check(d)
  d=copy.deepcopy(self.answer);d['update']['prior_conditions'][0]['prior_stated_state']='active'
  with self.assertRaises(ValueError):self.check(d)
 def test_trigger_future_time_rejected(self):
  d=copy.deepcopy(self.answer);d['update']['prior_conditions'][0]['first_knowable_at']='2026-11-04T16:00:00-05:00'
  with self.assertRaises(ValueError):self.check(d)
 def test_forecast_review_identity_and_arithmetic_rejected(self):
  for key,value in [('target_session','2026-11-04'),('realized_return_decimal',0),('state','pending')]:
   d=copy.deepcopy(self.answer);d['update']['prior_forecast_review'][0][key]=value
   with self.assertRaises(ValueError):self.check(d)
 def test_forecast_domains_horizons_and_abstention(self):
  for key,value in [('p_up',2),('horizon_sessions',5),('q10',.2),('status','not_estimated')]:
   d=copy.deepcopy(self.answer);d['forecasts'][0][key]=value
   with self.assertRaises(ValueError):self.check(d)
 def test_review_error_does_not_erase_current_forecast(self):
  d=copy.deepcopy(self.answer);d['update']['prior_forecast_review'][0]['realized_return_decimal']=0
  with self.assertRaises(ValueError):self.check(d)
  self.assertEqual(forecast_submission(json.dumps(d),self.req,self.packet,schema())['forecasts'][0]['p_up'],.5)
 def test_source_capture_clock_not_observation(self):
  d=copy.deepcopy(self.answer);d['sources']=[{'source_id':'s','url':'https://example.com','published_at':None,'version_available_at':None,'observation_end':'2026-12-13T00:00:00+00:00','timing_status':'reconstructed_history','usage':'capture wronglyasobservation'}]
  with self.assertRaises(ValueError):self.check(d)

class MetricChecks(unittest.TestCase):
 def test_handcomputed_losses(self):
  from evaluate import losses
  x=losses({'p_up':.75,'q10':-.1,'q50':0,'q90':.2},.1)
  self.assertAlmostEqual(x['brier'],.0625);self.assertAlmostEqual(x['median_mae'],.1);self.assertAlmostEqual(x['mean_twice_pinball'],.16/3);self.assertEqual(x['interval80_contains'],1)
 def test_calendar_holiday_and_early_close(self):
  from prepare import cal
  from datetime import date
  self.assertEqual(str(cal.target(date(2026,11,20),5)),'2026-11-30');self.assertEqual(cal.close_at(date(2026,11,27)).hour,13)

if __name__=='__main__':unittest.main()
