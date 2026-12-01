# AZ-900 Practice Assessment 6 (Nov 30, 2026, 80%): the 10 misses: one item set per miss, all flagged weak (miss=True)
# so drills serve them first. Own wording, not Microsoft's. Re-running replaces the earlier pa4 items.
#   python3 content/az900_pa6.py && python3 build.py
import json, random, os
P = os.path.join(os.path.dirname(__file__), '..', 'src', 'data_packs.json')
R = random.Random(1130)
CARDS, QS, DUELS = [], [], []
QT = {'benefits': (1, 'Benefits', 'Benefits of the cloud'), 'types': (1, 'Service types', 'Service types'),
      'shared': (1, 'Shared responsibility', 'Shared responsibility'),
      'regions': (2, 'Regions and zones', 'Regions and zones'), 'hier': (2, 'Hierarchy', 'Management hierarchy'), 'compute': (2, 'Compute', 'Compute'),
      'cost': (3, 'Cost', 'Cost management'), 'gov': (3, 'Governance', 'Governance'), 'mgmt': (3, 'Management', 'Managing and deploying'), 'mon': (3, 'Monitoring', 'Monitoring'),
      'costmodel': (1, 'Cost model', 'Pricing and cost model'), 'sec': (2, 'Security', 'Identity and security'), 'id': (2, 'Identity', 'Identity and security'),
      'models': (1, 'Cloud models', 'Cloud models'), 'net': (2, 'Networking', 'Networking')}
TAG = dict(miss=True, pa6=True)

def C(t, front, back):
    d, _, ct = QT[t]; CARDS.append(dict(id='c%d' % (601 + len(CARDS)), d=d, topic=ct, front=front, back=back, **TAG))
def _q(t, **k):
    d, qt, _ = QT[t]; x = dict(id='q%d' % (601 + len(QS)), d=d, topic=qt); x.update(k); x.update(TAG); QS.append(x)
def Q(t, q, right, wrong, why):
    right = [right] if isinstance(right, str) else right
    opts = right + wrong; assert len(opts) == 4 and len(set(opts)) == 4, q
    if len(right) == 2: assert 'TWO' in q, q
    R.shuffle(opts); _q(t, q=q, opts=opts, ans=sorted(opts.index(r) for r in right), why=why, kind='one' if len(right) == 1 else 'two')
def M(t, q, pairs, why):
    rows = [a for a, _ in pairs]; ch = [b for _, b in pairs]; order = ch[:]; R.shuffle(order)
    _q(t, type='match', kind='match', q=q, rows=rows, choices=order, ans=[order.index(c) for c in ch], why=why)
def D(t, a, b, clue, ans, why):
    DUELS.append(dict(id='d%d' % (601 + len(DUELS)), d=QT[t][0], a=a, b=b, clue=clue, ans=ans, why=why, **TAG))

# ---------- Nov 30 misses ----------
Q('models', "You keep most servers in your own datacenter and move a few of them to Azure. Which deployment model is this?", "Hybrid cloud", ["Public cloud", "Private cloud", "Multi-cloud"], "On-premises plus public cloud working together = hybrid. Public cloud would mean everything runs at the provider.")
D('models', "Hybrid cloud", "Public cloud", "Some servers stay on-site, a few move to Azure.", 0, "Mix of your datacenter and the cloud = hybrid.")
Q('shared', "In which TWO models does the customer manage the operating system?", ["IaaS", "On-premises"], ["SaaS", "PaaS"], "You manage the OS on-premises and in IaaS. In PaaS and SaaS the provider does.")
Q('types', "Which Azure service is IaaS?", "Azure Virtual Machines", ["Azure Cosmos DB", "Azure App Service", "Azure Functions"], "VMs are IaaS. Cosmos DB, App Service and Functions are PaaS: you never see their OS.")
D('types', "Azure Virtual Machines", "Azure Cosmos DB", "An IaaS offering where you manage the OS.", 0, "VMs = IaaS. Cosmos DB = PaaS database.")
Q('regions', "You need a copy of your resources in another region of the same geography in case a disaster takes out your primary region. What should you use?", "Region pairs", ["Availability zones", "Resource groups", "Availability sets"], "Zones protect against a datacenter failure inside one region. A whole-region disaster needs the paired region.")
D('regions', "Region pairs", "Availability zones", "A natural disaster takes out the whole primary region.", 0, "Whole region down = region pairs. One datacenter down = zones.")
Q('compute', "Mac, iPad and Android users must run Windows-only apps. What should you use?", "Azure Virtual Desktop", ["Azure Functions", "Azure Container Instances", "Azure App Service"], "Azure Virtual Desktop streams a cloud-hosted Windows desktop and apps to any device.")
D('compute', "Azure Virtual Desktop", "Azure Functions", "Give Mac and Android users a Windows desktop.", 0, "Windows desktop on any device = Azure Virtual Desktop. Functions runs code on events.")
Q('net', "You set up a Site-to-Site VPN. Which Azure object describes the on-premises side (its public IP and address ranges)?", "A local network gateway", ["A network security group", "A virtual network gateway", "A route table"], "The local network gateway represents your on-premises network. The virtual network gateway (VPN gateway) is the Azure side.")
D('net', "Local network gateway", "Virtual network gateway", "Represents the on-premises network in a Site-to-Site VPN.", 0, "Local = your site. Virtual network gateway = the VPN gateway in Azure.")
Q('cost', "A VM is used only from 9:00 to 17:00. How do you cut cost but keep its disks and data?", "Deallocate it when not in use", ["Resize it to a smaller size", "Delete it each night", "Move it to another region"], "A deallocated VM stops compute billing; its disks stay (and still bill for storage). Resizing still bills 24 hours a day.")
Q('gov', "You must make sure VMs can only be deployed in one Azure region. What should you use?", "Azure Policy", ["Microsoft Defender for Cloud", "A resource lock", "Azure Advisor"], "Allowed locations is a Policy. Defender for Cloud assesses security posture; it does not decide where resources can go.")
D('gov', "Azure Policy", "Microsoft Defender for Cloud", "Only allow deployments in one region.", 0, "Rules about what can be deployed = Policy. Security posture and threats = Defender for Cloud.")
Q('mgmt', "You want to describe the resources to deploy in a declarative JSON file. What should you use?", "ARM templates", ["Azure CLI", "Azure PowerShell", "Azure Arc"], "ARM templates are declarative JSON (Bicep is the newer language for the same thing). CLI and PowerShell run commands step by step.")
D('mgmt', "ARM templates", "Azure CLI", "Declarative JSON that describes the resources.", 0, "Declarative file = ARM template. Imperative commands = CLI.")
Q('mon', "A custom solution must scale an app up or down when CPU crosses a threshold. What should it include?", "Azure Monitor", ["Application Insights", "Azure Advisor", "Azure Service Health"], "Monitor collects metrics like CPU and drives autoscale. Application Insights watches app performance and finds anomalies.")
C('compute', "Azure Virtual Desktop vs Functions vs containers?", "**Azure Virtual Desktop:** Windows desktop and apps streamed to any device (Mac, iOS, Android). **Functions:** serverless code on events. **Container Instances / AKS:** run containers.")
C('net', "Site-to-Site VPN parts?", "**Virtual network gateway (VPN gateway):** the Azure side, in a GatewaySubnet. **Local network gateway:** describes your on-premises site (public IP, address ranges). **Connection:** links the two.")

# ---------- self-checks, then write ----------
data = json.load(open(P, encoding='utf-8')); pk = data['packs']['az900']
for k, new in (('cards', CARDS), ('questions', QS), ('duels', DUELS)):
    base = [x for x in pk[k] if not x.get('pa6')]
    ids = {x['id'] for x in base}; assert not ids & {x['id'] for x in new}, k
    pk[k] = base + new
qt = {t for s in pk['sections'] for t in s['qtopics']}; ct = {t for s in pk['sections'] for t in s['topics']}
assert all(q['topic'] in qt for q in QS), [q['topic'] for q in QS if q['topic'] not in qt]
assert all(c['topic'] in ct for c in CARDS), [c['topic'] for c in CARDS if c['topic'] not in ct]
for d in DUELS: assert d['ans'] in (0, 1) and d['a'] != d['b']
json.dump(data, open(P, 'w', encoding='utf-8'), ensure_ascii=False)
print('az900 pa6:', len(CARDS), 'cards,', len(QS), 'questions,', len(DUELS), 'duels; totals', {k: len(pk[k]) for k in ('cards', 'questions', 'duels')})
