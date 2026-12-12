"""Dec 12 2026: direct Lendflow API application form (client request). Posts to /api/lendflow-apply.
Field names follow Lendflow's business_/personal_/funding_ prefixes; confirm the full list against the API docs."""

FORM = """<h2 id="business-application">Business funding application</h2>
<p>Applying for your contracting business? Complete this form and upload your documents. Our team and the lender review it together. AL Elite Financing is a matching service and not a lender.</p>
<form id="lf-form" class="form" novalidate style="max-width:640px;display:grid;gap:12px">
<label>Business legal name<input name="business_legal_name" required autocomplete="organization"></label>
<label>Business EIN<input name="business_ein" inputmode="numeric" placeholder="12-3456789" required></label>
<label>First name<input name="personal_first_name" required autocomplete="given-name"></label>
<label>Last name<input name="personal_last_name" required autocomplete="family-name"></label>
<label>Email<input type="email" name="personal_email" required autocomplete="email"></label>
<label>Mobile phone<input type="tel" name="personal_phone" required autocomplete="tel"></label>
<label>Funding amount requested (USD)<input name="funding_amount_requested" inputmode="numeric" required></label>
<label>Documents (PDF, PNG or JPG, up to 3 MB each, max 3)<input type="file" id="lf-files" accept=".pdf,.png,.jpg,.jpeg" multiple></label>
<button class="btn" type="submit" id="lf-btn">Submit application</button>
<p id="lf-msg" role="status" aria-live="polite"></p>
</form>
<script>
(function(){
var f=document.getElementById('lf-form'); if(!f) return;
var msg=document.getElementById('lf-msg'), btn=document.getElementById('lf-btn');
function b64(file){return new Promise(function(ok,no){var r=new FileReader();r.onload=function(){ok(String(r.result).split(',')[1]||'')};r.onerror=no;r.readAsDataURL(file)})}
f.addEventListener('submit',async function(e){
 e.preventDefault(); msg.textContent='';
 var fields={}; new FormData(f).forEach(function(v,k){if(typeof v==='string')fields[k]=v});
 for(var k of ['business_legal_name','business_ein','personal_first_name','personal_last_name','personal_email','personal_phone','funding_amount_requested']){ if(!fields[k]){msg.textContent='Please complete all fields.';return;} }
 var picked=[].slice.call(document.getElementById('lf-files').files);
 if(picked.length>3){msg.textContent='Please attach up to 3 files.';return;}
 for(var p of picked){ if(p.size>3*1024*1024){msg.textContent=p.name+' is over 3 MB.';return;} }
 btn.disabled=true; msg.textContent='Submitting...';
 try{
  var files=[]; for(var p of picked){files.push({name:p.name,type:p.type,data:await b64(p)})}
  var r=await fetch('/api/lendflow-apply',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:fields,files:files})});
  var j=await r.json().catch(function(){return {}});
  if(r.ok&&j.ok){ f.reset(); msg.textContent=j.upload_error?'Application received. Your documents did not upload, so our team will contact you for them.':'Application received. Our team will be in touch shortly.'; }
  else msg.textContent='We could not submit your application. Please try again or book a call with our team.';
 }catch(err){ msg.textContent='We could not submit your application. Please try again or book a call with our team.'; }
 btn.disabled=false;
});
})();
</script>"""
