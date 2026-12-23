# Shared implementation: used by BOTH the gate and its controls, so the controls
# genuinely exercise the gate (pase 110 found a control that tested a DIFFERENT
# implementation and therefore controlled nothing).
# Walks table STRUCTURE: after a separator row, everything is BODY and nothing in
# it can be a header, however header-like its text looks. A data cell whose value
# happens to be a column-ish word (LICENSE, Repo, Licencia) is DATA, not a header.
BEGIN{ FS="|"; inbody=0; bad=0 }
/^\|[[:space:]]*-{2,}/ { inbody=1; next }          # separator -> body starts
/^\|/ {
  if (inbody==0) { next }                          # header row, legitimately
  n=split($0,c,"|"); allmeta=1; cells=0
  for(i=2;i<n;i++){
    v=c[i]; gsub(/^[[:space:]]+|[[:space:]]+$/,"",v); gsub(/\*\*/,"",v)
    if(v=="") continue
    cells++
    if(v!~/^(Nombre|Name|Repo|Repository|Licencia|License|Licence|Descripcion|Description|Stars|URL|Link|TBD|TODO|XXX|example|ejemplo|\?\?\?)$/) allmeta=0
  }
  if(cells>=2 && allmeta==1){ bad++; printf("  ROW-AS-DATA line %d: %s\n", FNR, substr($0,1,100)) }
  next
}
!/^\|/ { inbody=0 }                                # table ended
END{ exit (bad>0?1:0) }
