"""Initialize the database with schema and comprehensive seed data."""

import json

from app import create_app
from models import (
    AcknowledgmentMention,
    Relationship,
    Researcher,
    Thesis,
    db,
)


def R(name, name_zh=None, institution=None, position=None, areas=None, bio=None, inspire_id=None):
    """Helper to create a Researcher."""
    return Researcher(
        name=name,
        name_zh=name_zh,
        inspire_id=inspire_id,
        current_institution=institution,
        current_position=position,
        research_areas=json.dumps(areas) if areas else None,
        bio=bio,
    )


def seed_sample_data():
    """Insert comprehensive nuclear physics researchers."""

    # =====================================================================
    # RESEARCHERS - organized by lineage / group
    # =====================================================================
    researchers = {}

    # --- Founding Figures / Nobel Laureates ---
    researchers["hans_bethe"] = R(
        "Hans Bethe", institution="Cornell University",
        position="Professor (1906–2005)", inspire_id="INSPIRE-00100792",
        areas=["nuclear reactions", "stellar nucleosynthesis", "nuclear astrophysics"],
        bio="Nobel Prize 1967. Foundational contributions to nuclear physics and astrophysics.",
    )
    researchers["gerald_brown"] = R(
        "Gerald E. Brown", institution="Stony Brook University",
        position="Distinguished Professor (1926–2013)", inspire_id="INSPIRE-01004280",
        areas=["nuclear many-body theory", "compact stars", "chiral symmetry"],
        bio="Pioneer in nuclear many-body theory, chiral symmetry restoration, and compact star physics.",
    )
    researchers["ben_mottelson"] = R(
        "Ben Mottelson", institution="Niels Bohr Institute",
        position="Professor (1926–2022)", inspire_id="INSPIRE-01005684",
        areas=["nuclear structure", "collective motion"],
        bio="Nobel Prize 1975. Discovery of the connection between collective motion and particle motion in atomic nuclei.",
    )
    researchers["aage_bohr"] = R(
        "Aage Bohr", institution="Niels Bohr Institute",
        position="Professor (1922–2009)", inspire_id="INSPIRE-01004149",
        areas=["nuclear structure", "collective motion"],
        bio="Nobel Prize 1975. Theoretical framework for nuclear collective motion.",
    )
    researchers["td_lee"] = R(
        "Tsung-Dao Lee", name_zh="李政道", institution="Columbia University",
        position="University Professor Emeritus (1926–2024)", inspire_id="INSPIRE-01003218",
        areas=["particle physics", "QCD", "nuclear matter"],
        bio="Nobel Prize 1957. Proposed parity violation; later pioneered ideas on abnormal nuclear states and QGP.",
    )
    researchers["frank_wilczek"] = R(
        "Frank Wilczek", institution="MIT / Arizona State University",
        position="Professor", inspire_id="INSPIRE-01012730",
        areas=["QCD", "asymptotic freedom", "quark matter"],
        bio="Nobel Prize 2004. Co-discovery of asymptotic freedom in QCD.",
    )
    researchers["david_gross"] = R(
        "David Gross", institution="UCSB / KITP",
        position="Chancellor's Chair Professor", inspire_id="INSPIRE-01005097",
        areas=["QCD", "asymptotic freedom", "string theory"],
        bio="Nobel Prize 2004. Co-discovery of asymptotic freedom.",
    )

    # --- Frankfurt School (Walter Greiner lineage) ---
    researchers["walter_greiner"] = R(
        "Walter Greiner", institution="Goethe University Frankfurt",
        position="Professor (1935–2016)", inspire_id="INSPIRE-01003538",
        areas=["nuclear physics", "heavy-ion collisions", "QED of strong fields"],
        bio="Founded the Frankfurt school of theoretical nuclear physics. Author of influential textbook series.",
    )
    researchers["horst_stoecker"] = R(
        "Horst Stöcker", institution="Goethe University Frankfurt / GSI / FIAS",
        position="Professor", inspire_id="INSPIRE-00076698",
        areas=["heavy-ion collisions", "QGP", "nuclear equation of state"],
        bio="Pioneer in hydrodynamic modeling of heavy-ion collisions. Former GSI Director.",
    )
    researchers["berndt_mueller"] = R(
        "Berndt Müller", institution="Duke University / BNL",
        position="Professor Emeritus", inspire_id="INSPIRE-00114076",
        areas=["QCD", "quark-gluon plasma", "heavy-ion collisions"],
        bio="Pioneer in theoretical nuclear physics. Former BNL Associate Lab Director for Nuclear and Particle Physics.",
    )
    researchers["johann_rafelski"] = R(
        "Johann Rafelski", institution="University of Arizona",
        position="Professor", inspire_id="INSPIRE-00075164",
        areas=["strangeness in QGP", "heavy-ion collisions", "QED strong fields"],
        bio="Proposed strangeness enhancement as a QGP signature (with R. Hagedorn).",
    )
    researchers["carsten_greiner"] = R(
        "Carsten Greiner", institution="Goethe University Frankfurt",
        position="Professor", inspire_id="INSPIRE-00067979",
        areas=["transport theory", "QGP", "heavy-ion collisions"],
        bio="Expert in transport theory and non-equilibrium dynamics of QGP.",
    )
    researchers["marcus_bleicher"] = R(
        "Marcus Bleicher", institution="Goethe University Frankfurt",
        position="Professor", inspire_id="INSPIRE-00067695",
        areas=["UrQMD", "heavy-ion collisions", "transport theory"],
        bio="Co-developer of the UrQMD transport model.",
    )
    researchers["hannah_petersen"] = R(
        "Hannah Petersen", institution="Goethe University Frankfurt / GSI",
        position="Professor", inspire_id="INSPIRE-00285637",
        areas=["heavy-ion collisions", "hybrid models", "transport theory"],
        bio="Developer of hybrid hydro+transport approaches for heavy-ion collisions. Helmholtz Young Investigator.",
    )
    researchers["jan_steinheimer"] = R(
        "Jan Steinheimer", institution="FIAS Frankfurt",
        position="Senior Researcher", inspire_id="INSPIRE-00304082",
        areas=["QCD phase diagram", "heavy-ion collisions", "machine learning"],
        bio="Researcher in QCD thermodynamics and phase transitions at high baryon density.",
    )

    # --- QGP Pioneers / Stony Brook / Columbia ---
    researchers["edward_shuryak"] = R(
        "Edward Shuryak", institution="Stony Brook University",
        position="Distinguished Professor", inspire_id="INSPIRE-00076115",
        areas=["QGP", "instantons", "strongly coupled plasma"],
        bio="Coined the term 'quark-gluon plasma'. Pioneer in QCD vacuum structure and sQGP.",
    )
    researchers["miklos_gyulassy"] = R(
        "Miklos Gyulassy", institution="Columbia University",
        position="Professor", inspire_id="INSPIRE-00066758",
        areas=["jet quenching", "QGP", "heavy-ion collisions"],
        bio="Pioneer of jet quenching theory (GLV formalism) and parton energy loss in QGP.",
    )
    researchers["derek_teaney"] = R(
        "Derek Teaney", institution="Stony Brook University",
        position="Professor", inspire_id="INSPIRE-00079696",
        areas=["viscous hydrodynamics", "QGP", "heavy-ion collisions"],
        bio="Pioneer in applying viscous hydrodynamics to RHIC collisions. Predicted small eta/s.",
    )
    researchers["larry_mclerran"] = R(
        "Larry McLerran", institution="University of Washington / BNL",
        position="Professor", inspire_id="INSPIRE-00073746",
        areas=["color glass condensate", "glasma", "QCD at high density"],
        bio="Co-developer of the Color Glass Condensate framework.",
    )
    researchers["dmitri_kharzeev"] = R(
        "Dmitri Kharzeev", institution="Stony Brook University / BNL",
        position="Distinguished Professor", inspire_id="INSPIRE-00071397",
        areas=["chiral magnetic effect", "QCD topology", "heavy-ion collisions"],
        bio="Proposed the Chiral Magnetic Effect. Expert on topological effects in QCD.",
    )
    researchers["raju_venugopalan"] = R(
        "Raju Venugopalan", institution="Brookhaven National Laboratory",
        position="Senior Physicist", inspire_id="INSPIRE-00079992",
        areas=["color glass condensate", "saturation physics", "heavy-ion collisions"],
        bio="Co-developer of CGC effective theory. Key contributor to saturation physics.",
    )
    researchers["peter_jacobs"] = R(
        "Peter Jacobs", institution="Lawrence Berkeley National Laboratory",
        position="Senior Scientist",
        areas=["jet quenching", "STAR experiment", "heavy-ion collisions"],
        bio="Experimental physicist. Key contributor to jet measurements at RHIC.",
    )

    # --- MIT / Krishna Rajagopal group ---
    researchers["krishna_rajagopal"] = R(
        "Krishna Rajagopal", institution="MIT",
        position="Professor / Vice Chancellor", inspire_id="INSPIRE-00075147",
        areas=["color superconductivity", "QGP", "AdS/CFT"],
        bio="Pioneer in color superconductivity and applications of holography to QGP.",
    )
    researchers["hong_liu_mit"] = R(
        "Hong Liu", name_zh="刘洪", institution="MIT",
        position="Professor", inspire_id="INSPIRE-00072760",
        areas=["AdS/CFT", "quark-gluon plasma", "string theory"],
        bio="Leading researcher applying gauge/gravity duality to QGP and condensed matter.",
    )
    researchers["urs_wiedemann"] = R(
        "Urs Achim Wiedemann", institution="CERN",
        position="Senior Staff Physicist", inspire_id="INSPIRE-00080502",
        areas=["jet quenching", "BDMPS-Z", "heavy-ion collisions"],
        bio="Co-developer of the BDMPS-Z formalism for medium-induced gluon radiation.",
    )

    # --- Ohio State / Heinz group ---
    researchers["ulrich_heinz"] = R(
        "Ulrich Heinz", institution="Ohio State University",
        position="Distinguished University Professor", inspire_id="INSPIRE-00065637",
        areas=["relativistic heavy-ion physics", "quark-gluon plasma", "hydrodynamics"],
        bio="Leading theorist in QGP hydrodynamics. Developer of VISH2+1 viscous hydro code.",
    )
    researchers["chun_shen"] = R(
        "Chun Shen", name_zh="沈淳", institution="Wayne State University",
        position="Associate Professor", inspire_id="INSPIRE-00306196",
        areas=["relativistic hydrodynamics", "heavy-ion collisions", "iEBE-VISHNU"],
        bio="Developer of iEBE-VISHNU framework. Expert in viscous hydrodynamic modeling.",
    )
    researchers["huichao_song"] = R(
        "Huichao Song", name_zh="宋慧超", institution="Peking University",
        position="Professor", inspire_id="INSPIRE-00282190",
        areas=["hydrodynamics", "heavy-ion collisions", "QGP transport"],
        bio="Leading researcher in viscous hydrodynamics applied to RHIC and LHC collisions.",
    )
    researchers["pasi_huovinen"] = R(
        "Pasi Huovinen", institution="University of Wrocław",
        position="Professor", inspire_id="INSPIRE-00068855",
        areas=["hydrodynamics", "QCD equation of state", "heavy-ion collisions"],
        bio="Pioneer in ideal and viscous hydrodynamic simulations for heavy-ion collisions.",
    )
    researchers["matthew_luzum"] = R(
        "Matthew Luzum", institution="University of São Paulo",
        position="Professor", inspire_id="INSPIRE-00302994",
        areas=["hydrodynamics", "flow", "initial conditions"],
        bio="Expert in hydrodynamic modeling and flow observables in heavy-ion collisions.",
    )

    # --- Duke group (Müller / Bass) ---
    researchers["steffen_bass"] = R(
        "Steffen A. Bass", institution="Duke University",
        position="Professor of Physics", inspire_id="INSPIRE-00067811",
        areas=["heavy-ion collisions", "transport theory", "Bayesian analysis"],
        bio="Co-developer of UrQMD. Pioneer in Bayesian parameter estimation for QGP properties.",
    )
    researchers["jacquelyn_noronha_hostler"] = R(
        "Jacquelyn Noronha-Hostler", institution="University of Illinois",
        position="Associate Professor", inspire_id="INSPIRE-00386955",
        areas=["heavy-ion collisions", "hydrodynamics", "initial conditions"],
        bio="Expert in event-by-event hydrodynamics and initial-state fluctuations.",
    )
    researchers["jonah_bernhard"] = R(
        "Jonah Bernhard", institution="Duke University",
        position="PhD 2018",
        areas=["Bayesian analysis", "QGP properties", "heavy-ion collisions"],
        bio="Developed Bayesian model-to-data comparison framework for extracting QGP transport coefficients.",
    )
    researchers["scott_moreland"] = R(
        "J. Scott Moreland", institution="Duke University",
        position="PhD 2019",
        areas=["initial conditions", "TRENTo model", "heavy-ion collisions"],
        bio="Developer of the TRENTo initial-condition model for heavy-ion collisions.",
    )

    # --- McGill group ---
    researchers["charles_gale"] = R(
        "Charles Gale", institution="McGill University",
        position="James McGill Professor", inspire_id="INSPIRE-00065620",
        areas=["thermal radiation", "heavy-ion collisions", "QGP"],
        bio="Expert in electromagnetic probes of the quark-gluon plasma.",
    )
    researchers["sangyong_jeon"] = R(
        "Sangyong Jeon", institution="McGill University",
        position="Professor", inspire_id="INSPIRE-00071131",
        areas=["QCD", "heavy-ion collisions", "MUSIC hydro"],
        bio="Co-developer of the MUSIC (3+1)D hydrodynamic framework.",
    )
    researchers["bjorn_schenke"] = R(
        "Björn Schenke", institution="Brookhaven National Laboratory",
        position="Physicist", inspire_id="INSPIRE-00286876",
        areas=["color glass condensate", "IP-Glasma", "heavy-ion collisions"],
        bio="Developer of the IP-Glasma model for initial state dynamics in heavy-ion collisions.",
    )
    researchers["greg_jackson"] = R(
        "Greg Jackson", institution="CERN",
        position="Postdoctoral Researcher",
        areas=["QCD thermodynamics", "thermal field theory"],
        bio="Researcher in QCD thermodynamics and thermal field theory.",
    )

    # --- BNL theorists ---
    researchers["peter_petreczky"] = R(
        "Peter Petreczky", institution="Brookhaven National Laboratory",
        position="Senior Scientist", inspire_id="INSPIRE-00075037",
        areas=["lattice QCD", "QGP", "heavy quarkonium"],
        bio="Expert in lattice QCD at finite temperature and quarkonium in QGP.",
    )
    researchers["swagato_mukherjee"] = R(
        "Swagato Mukherjee", institution="Brookhaven National Laboratory",
        position="Physicist", inspire_id="INSPIRE-00316736",
        areas=["lattice QCD", "QCD phase diagram", "fluctuations"],
        bio="Expert in lattice QCD studies of QCD phase transitions and fluctuations.",
    )

    # --- LBNL / Berkeley ---
    researchers["volker_koch"] = R(
        "Volker Koch", institution="Lawrence Berkeley National Laboratory",
        position="Senior Scientist", inspire_id="INSPIRE-00071948",
        areas=["QCD phase diagram", "fluctuations", "heavy-ion collisions"],
        bio="Expert on conserved charge fluctuations and the QCD phase structure.",
    )
    researchers["xinnian_wang"] = R(
        "Xin-Nian Wang", name_zh="王新年", institution="LBNL / CCNU",
        position="Senior Scientist / Professor", inspire_id="INSPIRE-00080336",
        areas=["jet quenching", "HIJING model", "pQCD"],
        bio="Developer of the HIJING Monte Carlo model. Pioneer in jet tomography of QGP.",
    )

    # --- Tetsufumi Hirano (Tokyo) ---
    researchers["tetsufumi_hirano"] = R(
        "Tetsufumi Hirano", name_zh=None, institution="Sophia University, Tokyo",
        position="Professor", inspire_id="INSPIRE-00068639",
        areas=["hydrodynamics", "heavy-ion collisions", "QGP"],
        bio="Pioneer in (3+1)D ideal hydrodynamic simulations for heavy-ion collisions at RHIC.",
    )

    # --- Paul Romatschke ---
    researchers["paul_romatschke"] = R(
        "Paul Romatschke", institution="University of Colorado Boulder",
        position="Professor", inspire_id="INSPIRE-00075270",
        areas=["viscous hydrodynamics", "AdS/CFT", "resurgence"],
        bio="Co-formulated Israel-Stewart-type viscous hydrodynamics for QGP. Author of 'Relativistic Fluid Dynamics In and Out of Equilibrium'.",
    )
    researchers["ulrike_romatschke"] = R(
        "Ulrike Romatschke", institution="University of Colorado Boulder",
        position="Researcher",
        areas=["viscous hydrodynamics", "heavy-ion collisions"],
        bio="Co-developer of 2+1D viscous hydrodynamic simulations for heavy-ion collisions.",
    )

    # --- Nuclear structure ---
    researchers["witek_nazarewicz"] = R(
        "Witold Nazarewicz", institution="Michigan State University / FRIB",
        position="FRIB Chief Scientist / University Distinguished Professor", inspire_id="INSPIRE-00073942",
        areas=["nuclear structure", "DFT", "rare isotopes"],
        bio="Leading nuclear structure theorist. Chief Scientist of the Facility for Rare Isotope Beams.",
    )
    researchers["jacek_dobaczewski"] = R(
        "Jacek Dobaczewski", institution="University of York",
        position="Professor", inspire_id="INSPIRE-00066282",
        areas=["nuclear DFT", "nuclear structure", "symmetry breaking"],
        bio="Expert in nuclear density functional theory and symmetry-breaking effects.",
    )

    # --- Chinese nuclear physics community ---
    researchers["qun_wang"] = R(
        "Qun Wang", name_zh="王群", institution="University of Science and Technology of China",
        position="Professor", inspire_id="INSPIRE-00080307",
        areas=["spin polarization", "QGP", "heavy-ion collisions"],
        bio="Expert in spin polarization and vorticity in heavy-ion collisions.",
    )
    researchers["pengfei_zhuang"] = R(
        "Pengfei Zhuang", name_zh="庄鹏飞", institution="Tsinghua University",
        position="Professor", inspire_id="INSPIRE-00080804",
        areas=["quarkonium", "QCD phase transition", "chiral symmetry"],
        bio="Leading Chinese theorist in quarkonium physics and QCD phase transitions.",
    )
    researchers["huan_zhong_huang"] = R(
        "Huan-Zhong Huang", name_zh="黄焕中", institution="UCLA / Fudan University",
        position="Professor", inspire_id="INSPIRE-00068815",
        areas=["STAR experiment", "strangeness", "heavy-ion collisions"],
        bio="Key member of STAR experiment. Expert in strangeness and hyperon production.",
    )
    researchers["nu_xu"] = R(
        "Nu Xu", name_zh="许怒", institution="LBNL / CCNU",
        position="Senior Scientist / Professor", inspire_id="INSPIRE-00080711",
        areas=["STAR experiment", "heavy-ion collisions", "collectivity"],
        bio="Experimental leader in STAR. Former STAR spokesperson.",
    )
    researchers["yifei_zhang"] = R(
        "Yi-Fei Zhang", name_zh="张一飞", institution="USTC",
        position="Professor",
        areas=["STAR experiment", "heavy-ion collisions"],
        bio="Experimental physicist at STAR collaboration.",
    )
    researchers["jinhui_chen"] = R(
        "Jinhui Chen", name_zh="陈金辉", institution="Shanghai Institute of Applied Physics / Fudan University",
        position="Professor", inspire_id="INSPIRE-00305982",
        areas=["STAR experiment", "hypernuclei", "antimatter"],
        bio="Key contributor to discovery of anti-hypertriton and antimatter nuclei at STAR.",
    )
    researchers["guangyou_qin"] = R(
        "Guang-You Qin", name_zh="秦广友", institution="Central China Normal University",
        position="Professor", inspire_id="INSPIRE-00302999",
        areas=["jet quenching", "energy loss", "heavy-ion collisions"],
        bio="Expert in jet-medium interactions and parton energy loss in QGP.",
    )
    researchers["shanshan_cao"] = R(
        "Shanshan Cao", name_zh="曹杉杉", institution="Shandong University",
        position="Professor", inspire_id="INSPIRE-00392577",
        areas=["heavy flavor", "jet quenching", "Bayesian analysis"],
        bio="Expert in heavy quark dynamics and jet-medium interactions in QGP.",
    )
    researchers["longgang_pang"] = R(
        "Long-Gang Pang", name_zh="庞龙刚", institution="Central China Normal University",
        position="Professor", inspire_id="INSPIRE-00386831",
        areas=["hydrodynamics", "CLVisc", "machine learning"],
        bio="Developer of CLVisc GPU-based hydrodynamic code. Pioneer in ML applications to heavy-ion physics.",
    )
    researchers["jinfeng_liao"] = R(
        "Jinfeng Liao", name_zh="廖劲峰", institution="Indiana University",
        position="Professor", inspire_id="INSPIRE-00289919",
        areas=["chiral magnetic effect", "anomalous transport", "QGP"],
        bio="Expert in anomalous transport phenomena and chiral magnetic effect in QGP.",
    )
    researchers["shi_pu"] = R(
        "Shi Pu", name_zh="浦实", institution="University of Science and Technology of China",
        position="Professor", inspire_id="INSPIRE-00389207",
        areas=["spin hydrodynamics", "chiral kinetic theory", "vorticity"],
        bio="Expert in quantum kinetic theory, spin polarization and vorticity in heavy-ion collisions.",
    )
    researchers["baoyi_chen"] = R(
        "Baoyi Chen", name_zh="陈宝义", institution="Tianjin University",
        position="Professor", inspire_id="INSPIRE-00386614",
        areas=["quarkonium", "heavy flavor", "QGP"],
        bio="Expert in quarkonium dynamics in the quark-gluon plasma.",
    )
    researchers["zhe_xu"] = R(
        "Zhe Xu", name_zh="许哲", institution="Tsinghua University",
        position="Professor", inspire_id="INSPIRE-00080729",
        areas=["parton cascade", "BAMPS", "transport theory"],
        bio="Developer of the BAMPS parton cascade model.",
    )
    researchers["huanzhong_he"] = R(
        "Lie-Wen Chen", name_zh="陈列文", institution="Shanghai Jiao Tong University",
        position="Professor",
        areas=["nuclear equation of state", "symmetry energy", "neutron stars"],
        bio="Expert in nuclear symmetry energy and its astrophysical applications.",
    )
    researchers["fuqiang_wang"] = R(
        "Fuqiang Wang", name_zh="王福强", institution="Purdue University",
        position="Professor", inspire_id="INSPIRE-00080270",
        areas=["STAR experiment", "correlations", "heavy-ion collisions"],
        bio="STAR experimentalist. Expert in correlation and flow measurements.",
    )
    researchers["ygang_ma"] = R(
        "Yu-Gang Ma", name_zh="马余刚", institution="Fudan University",
        position="Professor / Academician", inspire_id="INSPIRE-00073572",
        areas=["nuclear fragmentation", "heavy-ion collisions", "nuclear astrophysics"],
        bio="Chinese Academician. Expert in nuclear fragmentation and multifragmentation.",
    )
    researchers["feng_liu"] = R(
        "Feng Liu", name_zh="刘峰", institution="Central China Normal University",
        position="Professor",
        areas=["heavy-ion collisions", "collectivity", "STAR experiment"],
        bio="Experimental physicist in heavy-ion collisions at STAR.",
    )
    researchers["shusu_shi"] = R(
        "Shusu Shi", name_zh="施树树",
        institution="Central China Normal University",
        position="Professor",
        areas=["STAR experiment", "BES program", "QCD critical point"],
        bio="Key contributor to STAR Beam Energy Scan program.",
    )
    researchers["xiaofeng_luo"] = R(
        "Xiaofeng Luo", name_zh="罗晓峰", institution="Central China Normal University",
        position="Professor", inspire_id="INSPIRE-00306028",
        areas=["fluctuations", "BES program", "QCD critical point"],
        bio="Leading experimentalist in higher-order fluctuation measurements for QCD critical point search.",
    )

    # --- Jet physics / pQCD ---
    researchers["xin_nian_wang_jr"] = R(
        "Yacine Mehtar-Tani", institution="Brookhaven National Laboratory",
        position="Physicist", inspire_id="INSPIRE-00336740",
        areas=["jet physics", "QCD", "medium-induced radiation"],
        bio="Expert in jet substructure and medium-induced radiation in QGP.",
    )
    researchers["abhijit_majumder"] = R(
        "Abhijit Majumder", institution="Wayne State University",
        position="Professor", inspire_id="INSPIRE-00073490",
        areas=["jet quenching", "JETSCAPE", "energy loss"],
        bio="PI of the JETSCAPE collaboration. Expert in jet modification in QGP.",
    )
    researchers["peter_arnold"] = R(
        "Peter Arnold", institution="University of Virginia",
        position="Professor", inspire_id="INSPIRE-00067459",
        areas=["finite temperature QCD", "LPM effect", "jet quenching"],
        bio="Expert in thermal field theory and the Arnold-Moore-Yaffe (AMY) formalism.",
    )
    researchers["guy_moore"] = R(
        "Guy D. Moore", institution="TU Darmstadt",
        position="Professor", inspire_id="INSPIRE-00073915",
        areas=["finite temperature QCD", "transport coefficients", "sphaleron rate"],
        bio="Co-developer of the AMY formalism. Expert in thermal QCD transport coefficients.",
    )

    # --- Lattice QCD for nuclear ---
    researchers["frithjof_karsch"] = R(
        "Frithjof Karsch", institution="Bielefeld University / BNL",
        position="Professor", inspire_id="INSPIRE-00071333",
        areas=["lattice QCD", "finite temperature", "QCD phase transition"],
        bio="Pioneer in lattice QCD at finite temperature. Key figure in HotQCD collaboration.",
    )
    researchers["claudia_ratti"] = R(
        "Claudia Ratti", institution="University of Houston",
        position="Professor", inspire_id="INSPIRE-00294076",
        areas=["lattice QCD", "QCD phase diagram", "fluctuations"],
        bio="Expert in lattice QCD and equation of state. Key contributor to HotQCD.",
    )

    # --- EIC / saturation physics ---
    researchers["yuri_kovchegov"] = R(
        "Yuri Kovchegov", institution="Ohio State University",
        position="Professor", inspire_id="INSPIRE-00071972",
        areas=["saturation physics", "small-x", "spin"],
        bio="Co-developer of the BK equation. Expert in small-x physics and helicity evolution.",
    )
    researchers["jianwei_qiu"] = R(
        "Jian-Wei Qiu", name_zh="邱建伟", institution="Jefferson Lab",
        position="Theory Center Director", inspire_id="INSPIRE-00075093",
        areas=["pQCD", "TMDs", "EIC physics"],
        bio="Leading theorist in QCD factorization and EIC physics.",
    )

    # --- Nuclear astrophysics ---
    researchers["andrew_steiner"] = R(
        "Andrew Steiner", institution="University of Tennessee",
        position="Associate Professor", inspire_id="INSPIRE-00076458",
        areas=["neutron stars", "nuclear equation of state", "Bayesian inference"],
        bio="Expert in neutron star structure and nuclear equation of state constraints.",
    )
    researchers["sanjay_reddy"] = R(
        "Sanjay Reddy", institution="University of Washington / INT",
        position="Professor", inspire_id="INSPIRE-00075196",
        areas=["neutron stars", "nuclear astrophysics", "neutrino physics"],
        bio="Expert in dense matter physics, neutrino interactions in supernovae, and neutron star mergers.",
    )
    researchers["chuck_horowitz"] = R(
        "Charles J. Horowitz", institution="Indiana University",
        position="Professor", inspire_id="INSPIRE-00068751",
        areas=["neutron-rich matter", "PREX", "nuclear astrophysics"],
        bio="Pioneer in neutron-rich matter and PREX parity-violating electron scattering.",
    )

    # --- More hydrodynamics / transport ---
    researchers["jorge_noronha"] = R(
        "Jorge Noronha", institution="University of Illinois",
        position="Professor", inspire_id="INSPIRE-00304043",
        areas=["relativistic hydrodynamics", "far-from-equilibrium", "QGP"],
        bio="Expert in foundations of relativistic hydrodynamics and far-from-equilibrium dynamics.",
    )
    researchers["amaresh_jaiswal"] = R(
        "Amaresh Jaiswal", institution="NISER Bhubaneswar",
        position="Associate Professor", inspire_id="INSPIRE-00386605",
        areas=["relativistic hydrodynamics", "viscous corrections", "heavy-ion collisions"],
        bio="Expert in derivations of relativistic dissipative hydrodynamics from kinetic theory.",
    )
    researchers["gabriel_denicol"] = R(
        "Gabriel Denicol", institution="Fluminense Federal University",
        position="Professor", inspire_id="INSPIRE-00386244",
        areas=["relativistic hydrodynamics", "transport coefficients", "kinetic theory"],
        bio="Expert in moment methods for relativistic hydrodynamics from kinetic theory.",
    )
    researchers["dirk_rischke"] = R(
        "Dirk H. Rischke", institution="Goethe University Frankfurt",
        position="Professor", inspire_id="INSPIRE-00075271",
        areas=["QCD phase diagram", "hydrodynamics", "compact stars"],
        bio="Expert in QCD phase structure, relativistic fluid dynamics, and compact star physics.",
    )
    researchers["mike_strickland"] = R(
        "Michael Strickland", institution="Kent State University",
        position="Professor", inspire_id="INSPIRE-00076719",
        areas=["anisotropic hydrodynamics", "quarkonium", "QGP"],
        bio="Developer of anisotropic hydrodynamics framework (aHydro).",
    )

    # --- Experimental leaders ---
    researchers["barbara_jacak"] = R(
        "Barbara Jacak", institution="UC Berkeley / LBNL",
        position="Director, LBNL Nuclear Science Division", inspire_id="INSPIRE-00071062",
        areas=["PHENIX", "jet quenching", "QGP"],
        bio="Former PHENIX spokesperson. Leader in experimental QGP discovery at RHIC.",
    )
    researchers["peter_braun_munzinger"] = R(
        "Peter Braun-Munzinger", institution="GSI Darmstadt",
        position="Senior Scientist", inspire_id="INSPIRE-00067813",
        areas=["ALICE experiment", "statistical hadronization", "heavy-ion collisions"],
        bio="Pioneer of the statistical hadronization model. ALICE founding member.",
    )
    researchers["johanna_stachel"] = R(
        "Johanna Stachel", institution="Heidelberg University",
        position="Professor", inspire_id="INSPIRE-00076295",
        areas=["ALICE experiment", "statistical hadronization", "dileptons"],
        bio="Former ALICE spokesperson. Expert in statistical hadronization and thermal model.",
    )
    researchers["jean_yves_ollitrault"] = R(
        "Jean-Yves Ollitrault", institution="CEA Saclay / IPhT",
        position="Directeur de Recherche", inspire_id="INSPIRE-00074526",
        areas=["anisotropic flow", "eccentricity", "heavy-ion collisions"],
        bio="Pioneer of the eccentricity-driven flow paradigm. Proposed elliptic flow as QGP signature.",
    )
    researchers["matthew_nguyen"] = R(
        "Matthew Nguyen", institution="CNRS / LLR Palaiseau",
        position="Researcher",
        areas=["CMS heavy-ion", "jet quenching", "boson-jet correlations"],
        bio="CMS heavy-ion physicist. Expert in jet measurements in Pb-Pb collisions.",
    )

    # --- Additional Chinese researchers ---
    researchers["yuxin_liu"] = R(
        "Yu-Xin Liu", name_zh="刘玉鑫", institution="Peking University",
        position="Professor", inspire_id="INSPIRE-00072867",
        areas=["QCD phase transitions", "DSE", "nuclear structure"],
        bio="Expert in Dyson-Schwinger equations and QCD phase structure.",
    )
    researchers["zongye_zhang"] = R(
        "Zong-Ye Zhang", name_zh="张宗烨", institution="Institute of High Energy Physics, CAS",
        position="Professor",
        areas=["nuclear structure", "shell model"],
        bio="Veteran Chinese nuclear physicist in nuclear structure theory.",
    )
    researchers["bingsong_zou"] = R(
        "Bing-Song Zou", name_zh="邹冰松", institution="Institute of Theoretical Physics, CAS",
        position="Professor", inspire_id="INSPIRE-00080821",
        areas=["hadron spectroscopy", "exotic hadrons", "nuclear physics"],
        bio="Expert in hadron spectroscopy and exotic hadronic states.",
    )
    researchers["liewen_chen"] = R(
        "Bao-An Li", name_zh="李保安", institution="Texas A&M University-Commerce",
        position="Regents Professor", inspire_id="INSPIRE-00072608",
        areas=["symmetry energy", "nuclear EOS", "heavy-ion collisions"],
        bio="Pioneer in constraining nuclear symmetry energy from heavy-ion collisions.",
    )

    # --- Add all to DB ---
    all_researchers = list(researchers.values())
    for r in all_researchers:
        db.session.add(r)
    db.session.flush()

    # Build a lookup by key
    rid = {k: v.id for k, v in researchers.items()}

    # =====================================================================
    # RELATIONSHIPS (advisor → student)
    # =====================================================================
    rels = [
        # --- Hans Bethe's lineage ---
        ("hans_bethe", "gerald_brown", "phd_advisor", "Cornell University"),

        # --- Gerald Brown's students ---
        ("gerald_brown", "edward_shuryak", "postdoc_mentor", "Stony Brook University"),

        # --- T.D. Lee's influence ---
        ("td_lee", "miklos_gyulassy", "phd_advisor", "Columbia University"),

        # --- Walter Greiner's students ---
        ("walter_greiner", "horst_stoecker", "phd_advisor", "Goethe University Frankfurt"),
        ("walter_greiner", "berndt_mueller", "phd_advisor", "Goethe University Frankfurt"),
        ("walter_greiner", "johann_rafelski", "phd_advisor", "Goethe University Frankfurt"),
        ("walter_greiner", "carsten_greiner", "phd_advisor", "Goethe University Frankfurt"),
        ("walter_greiner", "dirk_rischke", "phd_advisor", "Goethe University Frankfurt"),

        # --- Horst Stöcker's students ---
        ("horst_stoecker", "marcus_bleicher", "phd_advisor", "Goethe University Frankfurt"),
        ("horst_stoecker", "hannah_petersen", "phd_advisor", "Goethe University Frankfurt"),
        ("horst_stoecker", "jan_steinheimer", "phd_advisor", "Goethe University Frankfurt"),
        ("horst_stoecker", "steffen_bass", "phd_advisor", "Goethe University Frankfurt"),

        # --- Berndt Müller's students ---
        ("berndt_mueller", "steffen_bass", "postdoc_mentor", "Duke University"),
        ("berndt_mueller", "dmitri_kharzeev", "postdoc_mentor", "Duke University"),

        # --- Steffen Bass's students ---
        ("steffen_bass", "jacquelyn_noronha_hostler", "phd_advisor", "Duke University"),
        ("steffen_bass", "jonah_bernhard", "phd_advisor", "Duke University"),
        ("steffen_bass", "scott_moreland", "phd_advisor", "Duke University"),

        # --- Edward Shuryak's students ---
        ("edward_shuryak", "derek_teaney", "phd_advisor", "Stony Brook University"),
        ("edward_shuryak", "jinfeng_liao", "phd_advisor", "Stony Brook University"),

        # --- Miklos Gyulassy's students ---
        ("miklos_gyulassy", "xinnian_wang", "phd_advisor", "Columbia University / LBNL"),
        ("miklos_gyulassy", "guangyou_qin", "postdoc_mentor", "Columbia University"),

        # --- Ulrich Heinz's students ---
        ("ulrich_heinz", "chun_shen", "phd_advisor", "Ohio State University"),
        ("ulrich_heinz", "huichao_song", "phd_advisor", "Ohio State University"),
        ("ulrich_heinz", "matthew_luzum", "phd_advisor", "Ohio State University"),
        ("ulrich_heinz", "pasi_huovinen", "postdoc_mentor", "Ohio State University"),
        ("ulrich_heinz", "paul_romatschke", "postdoc_mentor", "Ohio State University"),
        ("ulrich_heinz", "amaresh_jaiswal", "postdoc_mentor", "Ohio State University"),
        ("ulrich_heinz", "gabriel_denicol", "postdoc_mentor", "Ohio State University"),

        # --- Charles Gale's students ---
        ("charles_gale", "bjorn_schenke", "phd_advisor", "McGill University"),
        ("charles_gale", "greg_jackson", "phd_advisor", "McGill University"),
        ("charles_gale", "sangyong_jeon", "postdoc_mentor", "McGill University"),

        # --- Sangyong Jeon ---
        ("sangyong_jeon", "bjorn_schenke", "postdoc_mentor", "McGill University"),
        ("sangyong_jeon", "longgang_pang", "postdoc_mentor", "McGill University"),

        # --- Larry McLerran ---
        ("larry_mclerran", "raju_venugopalan", "postdoc_mentor", "BNL"),
        ("larry_mclerran", "bjorn_schenke", "postdoc_mentor", "BNL"),

        # --- Frithjof Karsch ---
        ("frithjof_karsch", "peter_petreczky", "phd_advisor", "Bielefeld University"),
        ("frithjof_karsch", "swagato_mukherjee", "postdoc_mentor", "BNL"),
        ("frithjof_karsch", "claudia_ratti", "postdoc_mentor", "Bielefeld University"),

        # --- Xin-Nian Wang's students ---
        ("xinnian_wang", "guangyou_qin", "phd_advisor", "Central China Normal University / LBNL"),
        ("xinnian_wang", "shanshan_cao", "phd_advisor", "LBNL / Wayne State University"),
        ("xinnian_wang", "longgang_pang", "phd_advisor", "Central China Normal University"),

        # --- Abhijit Majumder ---
        ("abhijit_majumder", "shanshan_cao", "postdoc_mentor", "Wayne State University"),

        # --- Pengfei Zhuang's students ---
        ("pengfei_zhuang", "baoyi_chen", "phd_advisor", "Tsinghua University"),
        ("pengfei_zhuang", "zhe_xu", "phd_advisor", "Tsinghua University"),
        ("pengfei_zhuang", "shi_pu", "postdoc_mentor", "Tsinghua University"),

        # --- Qun Wang's students ---
        ("qun_wang", "shi_pu", "phd_advisor", "USTC"),

        # --- Nuclear structure ---
        ("ben_mottelson", "aage_bohr", "postdoc_mentor", "Niels Bohr Institute"),

        # --- Dirk Rischke's students ---
        ("dirk_rischke", "gabriel_denicol", "phd_advisor", "Goethe University Frankfurt"),
        ("dirk_rischke", "jorge_noronha", "phd_advisor", "Goethe University Frankfurt"),

        # --- Krishna Rajagopal ---
        ("frank_wilczek", "krishna_rajagopal", "phd_advisor", "Princeton / IAS"),

        # --- Jean-Yves Ollitrault ---
        ("jean_yves_ollitrault", "matthew_luzum", "postdoc_mentor", "CEA Saclay"),

        # --- Volker Koch ---
        ("gerald_brown", "volker_koch", "phd_advisor", "Stony Brook University"),

        # --- Peter Braun-Munzinger ---
        ("walter_greiner", "peter_braun_munzinger", "phd_advisor", "Goethe University Frankfurt"),

        # --- Johanna Stachel ---
        ("peter_braun_munzinger", "johanna_stachel", "postdoc_mentor", "GSI Darmstadt"),

        # --- Huichao Song's students at PKU ---
        ("huichao_song", "longgang_pang", "postdoc_mentor", "Peking University"),

        # --- Chun Shen's mentors ---
        ("chun_shen", "abhijit_majumder", "postdoc_mentor", "Wayne State University"),

        # --- Chuck Horowitz ---
        ("chuck_horowitz", "andrew_steiner", "phd_advisor", "Indiana University"),

        # --- Sanjay Reddy ---
        ("gerald_brown", "sanjay_reddy", "phd_advisor", "Stony Brook University"),

        # --- Yuri Kovchegov ---
        ("larry_mclerran", "yuri_kovchegov", "phd_advisor", "University of Minnesota"),
    ]

    n_rels = 0
    for adv_key, stu_key, rtype, inst in rels:
        adv_id = rid.get(adv_key)
        stu_id = rid.get(stu_key)
        if adv_id and stu_id:
            db.session.add(Relationship(
                advisor_id=adv_id, student_id=stu_id,
                relationship_type=rtype, institution=inst,
            ))
            n_rels += 1

    # =====================================================================
    # THESES
    # =====================================================================
    theses_data = [
        ("chun_shen", "Viscous QGP Hydrodynamics and Flow at RHIC and LHC", "PhD", "Ohio State University", 2014),
        ("huichao_song", "Causal Viscous Hydrodynamics for Relativistic Heavy Ion Collisions", "PhD", "Ohio State University", 2009),
        ("bjorn_schenke", "Collective Phenomena in the Non-Equilibrium Quark-Gluon Plasma", "PhD", "McGill University", 2008),
        ("derek_teaney", "The Effects of Viscosity on Spectra, Elliptic Flow, and HBT Radii", "PhD", "Stony Brook University", 2002),
        ("jacquelyn_noronha_hostler", "Hadron Production in Relativistic Heavy-Ion Collisions", "PhD", "Duke University", 2013),
        ("jonah_bernhard", "Bayesian Parameter Estimation for Relativistic Heavy-Ion Collisions", "PhD", "Duke University", 2018),
        ("scott_moreland", "Nuclear Collision Geometry and Initial Conditions", "PhD", "Duke University", 2019),
        ("hannah_petersen", "Microscopic Transport Calculations of Heavy-Ion Collisions", "PhD", "Goethe University Frankfurt", 2009),
        ("jan_steinheimer", "QCD Phase Transitions in Hybrid Approaches", "PhD", "Goethe University Frankfurt", 2010),
        ("gabriel_denicol", "Dissipative Relativistic Fluid Dynamics", "PhD", "Goethe University Frankfurt", 2012),
        ("jorge_noronha", "Aspects of Non-Equilibrium Dynamics in Strongly Coupled Plasmas", "PhD", "Goethe University Frankfurt", 2008),
        ("marcus_bleicher", "Relativistic Hadron-Hadron Collisions in the Ultra-Relativistic Quantum Molecular Dynamics Model", "PhD", "Goethe University Frankfurt", 1999),
        ("steffen_bass", "Microscopic Models for Ultrarelativistic Heavy Ion Collisions", "PhD", "Goethe University Frankfurt", 1998),
        ("paul_romatschke", "Causal Viscous Hydrodynamics for Central Heavy-Ion Collisions", "PhD", "TU Vienna", 2004),
        ("longgang_pang", "Relativistic Hydrodynamic Simulations on GPUs", "PhD", "Central China Normal University", 2014),
        ("guangyou_qin", "Jet Propagation and Energy Loss in the Quark-Gluon Plasma", "PhD", "Central China Normal University", 2009),
        ("shanshan_cao", "Heavy Quark Dynamics in the Quark-Gluon Plasma", "PhD", "Wayne State University", 2015),
        ("baoyi_chen", "Quarkonium Transport in the Quark-Gluon Plasma", "PhD", "Tsinghua University", 2014),
        ("shi_pu", "Quantum Kinetic Theory and Spin Transport in Relativistic Systems", "PhD", "USTC", 2012),
        ("claudia_ratti", "Lattice QCD and the QCD Phase Diagram", "PhD", "University of Bielefeld", 2003),
        ("matthew_luzum", "Viscous Hydrodynamic Modeling of Heavy Ion Collisions", "PhD", "Ohio State University", 2009),
        ("volker_koch", "Nuclear Many-Body Physics and the Quark Model", "PhD", "Stony Brook University", 1990),
        ("yuri_kovchegov", "Non-Abelian Weizsäcker-Williams Field and Color Glass Condensate", "PhD", "Columbia University", 1999),
        ("andrew_steiner", "Nuclear Structure and the Equation of State of Dense Matter", "PhD", "Indiana University", 2003),
        ("sanjay_reddy", "Neutrino Interactions in Dense Matter", "PhD", "Stony Brook University", 1997),
        ("jinfeng_liao", "Topology, Magnetic Field, and Strongly Coupled QGP", "PhD", "Stony Brook University", 2008),
        ("amaresh_jaiswal", "Relativistic Dissipative Hydrodynamics from Kinetic Theory", "PhD", "Tata Institute", 2014),
    ]

    n_theses = 0
    for key, title, degree, inst, year in theses_data:
        r_id = rid.get(key)
        if r_id:
            db.session.add(Thesis(
                researcher_id=r_id, title=title, degree=degree,
                institution=inst, year=year,
            ))
            n_theses += 1

    db.session.commit()

    n_researchers = len(all_researchers)
    print(f"Seeded {n_researchers} researchers, {n_rels} relationships, {n_theses} theses.")


def init_database(seed=True):
    app = create_app()
    with app.app_context():
        db.create_all()
        print("Database tables created.")
        if seed and Researcher.query.count() == 0:
            seed_sample_data()


if __name__ == "__main__":
    init_database()
