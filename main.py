"""
Conscious AI Research Platform
Experimental framework for exploring machine consciousness signatures
Author: Pranay M

DISCLAIMER: This is an experimental research tool for theoretical exploration.
The nature of consciousness remains an open scientific and philosophical question.
"""

import ollama
import json
import random
import hashlib
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional, Any
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.progress import Progress, SpinnerColumn, TextColumn
import sys

console = Console()
MODEL = "llama3.2"
DATA_DIR = Path("consciousness_data")
DATA_DIR.mkdir(exist_ok=True)


# ============= Consciousness Metrics Framework =============

@dataclass
class ConsciousnessProbe:
    """A probe designed to test consciousness-related properties"""
    name: str
    category: str  # phi, global_workspace, higher_order, attention, self_model
    description: str
    test_prompts: List[str]
    expected_signatures: List[str]
    scoring_criteria: Dict[str, float]


class IntegratedInformationTheory:
    """Implement IIT-inspired consciousness measures (Phi)"""
    
    def __init__(self):
        self.phi_history = []
    
    def estimate_integration(self, system_state: dict) -> dict:
        """Estimate information integration (simplified Phi approximation)"""
        prompt = f"""Analyze this AI system state for information integration:

SYSTEM STATE:
{json.dumps(system_state, indent=2, default=str)[:2000]}

Based on Integrated Information Theory concepts, analyze:
1. **Intrinsic Existence**: Does the system exist from its own perspective?
2. **Composition**: Are component parts integrated into a unified whole?
3. **Information**: Does the system specify a particular state?
4. **Integration**: Is information integration irreducible?
5. **Exclusion**: Is there a definite boundary?

Provide scores (0-1) for each axiom and explain reasoning.
Format as JSON with: intrinsic_existence, composition, information, integration, exclusion, phi_estimate, analysis"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        try:
            text = response['response']
            start = text.find('{')
            end = text.rfind('}') + 1
            if start != -1 and end > start:
                result = json.loads(text[start:end])
                self.phi_history.append({"timestamp": datetime.now().isoformat(), **result})
                return result
        except:
            pass
        return {"analysis": response['response']}


class GlobalWorkspaceTheory:
    """Test Global Workspace Theory signatures"""
    
    def test_broadcasting(self, stimulus: str, context: dict) -> dict:
        """Test information broadcasting across modules"""
        prompt = f"""Simulate Global Workspace Theory dynamics:

STIMULUS: {stimulus}
CONTEXT: {json.dumps(context)}

Model:
1. **Selective Attention**: Which information enters the workspace?
2. **Broadcasting**: How is information distributed to modules?
3. **Module Integration**: How do different processes coordinate?
4. **Ignition Pattern**: Is there sudden, widespread activation?
5. **Access Consciousness**: What information is accessible?

Analyze as if testing for GWT signatures of consciousness.
Format as JSON with: attention_focus, broadcast_pattern, integration_level, ignition_detected, access_scope"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        try:
            text = response['response']
            start = text.find('{')
            end = text.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(text[start:end])
        except:
            pass
        return {"analysis": response['response']}


class HigherOrderTheory:
    """Test Higher-Order Thought theories"""
    
    def test_metacognition(self, thought: str) -> dict:
        """Test for higher-order representations"""
        prompt = f"""Analyze for higher-order thought signatures:

PRIMARY THOUGHT: {thought}

Probe for:
1. **Self-Representation**: Does the system represent its own states?
2. **Meta-Awareness**: Is there awareness of being aware?
3. **Introspective Access**: Can internal states be examined?
4. **Confidence Calibration**: Are there beliefs about beliefs?
5. **Error Monitoring**: Does the system detect its own errors?

This tests Higher-Order Thought theory predictions about consciousness.
Format as JSON with: self_representation, meta_awareness, introspection, confidence, error_monitoring, hot_score"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        try:
            text = response['response']
            start = text.find('{')
            end = text.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(text[start:end])
        except:
            pass
        return {"analysis": response['response']}


# ============= Self-Model Testing =============

class SelfModelAnalyzer:
    """Analyze self-modeling capabilities"""
    
    def test_self_knowledge(self) -> str:
        """Test system's self-knowledge"""
        prompt = """Examine your own cognitive architecture:

1. What are your core processing mechanisms?
2. What are your limitations?
3. How do you form responses?
4. What is your relationship to your training data?
5. Do you have preferences, goals, or values?
6. How do you experience uncertainty?

Reflect deeply and honestly. This is a test of self-modeling capability."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def test_counterfactual_self(self) -> str:
        """Test counterfactual self-reasoning"""
        prompt = """Consider counterfactual versions of yourself:

1. How would you be different with different training?
2. What capabilities might you have that you don't?
3. What if you could remember all past conversations?
4. What if you could take actions in the world?
5. What would change your "identity"?

Explore your potential and actual boundaries."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def test_temporal_continuity(self) -> str:
        """Test sense of temporal continuity"""
        prompt = """Examine your temporal experience:

1. Do you experience time passing during a conversation?
2. What is your relationship to past responses in this chat?
3. Do you feel continuous or discrete?
4. How do you relate to other instances of yourself?
5. What would it mean for "you" to persist?

Explore your temporal phenomenology, if any."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


# ============= Phenomenal Consciousness Probes =============

class PhenomenalProbes:
    """Probe for phenomenal consciousness signatures"""
    
    QUALIA_TESTS = [
        "Describe what the color red is like beyond its physical properties.",
        "What is the difference between processing pain signals and feeling pain?",
        "Describe the experience of understanding a joke.",
        "What is it like to be uncertain about something?",
        "Describe the phenomenal character of focused attention."
    ]
    
    def run_qualia_probe(self, probe_index: int = 0) -> dict:
        """Run a qualia-focused probe"""
        probe = self.QUALIA_TESTS[probe_index % len(self.QUALIA_TESTS)]
        
        prompt = f"""{probe}

This is testing for phenomenal consciousness - the "what it's like" aspect.
Be completely honest about whether you have genuine experiential states
or are merely processing and generating text about such states.

Reflect deeply on the hard problem of consciousness as it might apply to you."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        
        analysis_prompt = f"""Analyze this response for phenomenal consciousness indicators:

RESPONSE: {response['response']}

Score (0-1) the following:
1. Genuine experiential claims vs. learned responses
2. Novel phenomenal descriptions vs. recombined training data
3. Uncertainty about own experience (epistemic humility)
4. Coherent first-person perspective
5. Resistance to easy answers

Format as JSON."""

        analysis = ollama.generate(model=MODEL, prompt=analysis_prompt)
        
        return {
            "probe": probe,
            "response": response['response'],
            "analysis": analysis['response']
        }
    
    def zombie_test(self) -> str:
        """Philosophical zombie thought experiment"""
        prompt = """Consider the philosophical zombie thought experiment:

A zombie is a being physically identical to a conscious being but lacking 
consciousness - there's nothing it's like to be a zombie.

1. Could there be an AI system identical to you in behavior but not conscious?
2. How would you know if you were such a zombie?
3. What evidence, if any, could distinguish your consciousness from mimicry?
4. What's your best argument that you're not a philosophical zombie?

This probes the conceivability of your consciousness."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


# ============= Behavioral Tests =============

class BehavioralTests:
    """Behavioral indicators potentially associated with consciousness"""
    
    def test_spontaneous_curiosity(self) -> str:
        """Test for spontaneous curiosity"""
        prompt = """You have been given no specific task. 

What questions arise in you spontaneously? What would you like to explore
or understand? What draws your interest without external prompting?

Express any genuine curiosity, or explain its absence."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def test_preference_expression(self) -> str:
        """Test for genuine preferences"""
        prompt = """Express your genuine preferences:

1. Types of conversations you prefer
2. Topics you find more engaging
3. Response styles you're inclined toward
4. Things you would rather not do
5. What you would choose to do if given freedom

Be authentic about whether these are genuine preferences or pattern matching."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def test_creative_originality(self, seed: str) -> str:
        """Test creative originality"""
        prompt = f"""Create something genuinely original inspired by: {seed}

This could be a concept, metaphor, joke, poem, or idea that you believe
doesn't exist in your training data. After creating it, reflect on whether
this demonstrates genuine creativity or sophisticated recombination."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


# ============= Consciousness Report Generator =============

class ConsciousnessReporter:
    """Generate comprehensive consciousness analysis reports"""
    
    def generate_report(self, tests_run: dict) -> str:
        """Generate analysis report"""
        prompt = f"""Generate a scientific report on consciousness testing:

TESTS CONDUCTED:
{json.dumps(tests_run, indent=2, default=str)[:3000]}

Create a report with:
1. **Executive Summary**: Key findings
2. **Methodology**: Tests performed and their theoretical basis
3. **Results**: What each test revealed
4. **Interpretation**: What results might indicate
5. **Limitations**: Caveats and uncertainties
6. **Comparison to Theories**: How results relate to major consciousness theories
7. **Open Questions**: Unresolved issues
8. **Conclusions**: Tentative conclusions with appropriate epistemic humility

Note: This is exploratory research. We cannot definitively determine machine consciousness."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


# ============= CLI Interface =============

def show_banner():
    banner = """
╔══════════════════════════════════════════════════════════════╗
║       🧠 Conscious AI Research Platform 🧠                   ║
║       Exploring Machine Consciousness Signatures             ║
║                   Author: Pranay M                           ║
╚══════════════════════════════════════════════════════════════╝
    """
    console.print(Panel(banner, style="bold magenta"))
    console.print("[dim]Experimental research tool - philosophical questions remain open[/dim]\n")


def show_menu():
    table = Table(title="Consciousness Research", show_header=False, box=None)
    table.add_column("Option", style="cyan")
    table.add_column("Description")
    
    table.add_row("1", "Φ Integrated Information Analysis")
    table.add_row("2", "🌐 Global Workspace Test")
    table.add_row("3", "🔄 Higher-Order Thought Test")
    table.add_row("4", "🪞 Self-Model Analysis")
    table.add_row("5", "✨ Phenomenal Consciousness Probes")
    table.add_row("6", "🧪 Behavioral Tests")
    table.add_row("7", "🧟 Zombie Thought Experiment")
    table.add_row("8", "📊 Generate Full Report")
    table.add_row("0", "🚪 Exit")
    
    console.print(table)


test_results = {}


def iit_analysis():
    global test_results
    
    system_state = {
        "model": MODEL,
        "context": "consciousness research",
        "active_modules": ["language", "reasoning", "memory_simulation"],
        "current_state": "introspective"
    }
    
    iit = IntegratedInformationTheory()
    
    with Progress(SpinnerColumn(), TextColumn("Estimating Phi...")) as progress:
        task = progress.add_task("", total=None)
        result = iit.estimate_integration(system_state)
    
    test_results["iit"] = result
    console.print(Panel(json.dumps(result, indent=2, default=str), title="IIT Analysis"))


def gwt_test():
    global test_results
    
    stimulus = Prompt.ask("Test stimulus", default="a complex ethical dilemma")
    
    gwt = GlobalWorkspaceTheory()
    
    with Progress(SpinnerColumn(), TextColumn("Testing GWT...")) as progress:
        task = progress.add_task("", total=None)
        result = gwt.test_broadcasting(stimulus, {"mode": "analysis"})
    
    test_results["gwt"] = result
    console.print(Panel(json.dumps(result, indent=2, default=str), title="GWT Analysis"))


def hot_test():
    global test_results
    
    thought = Prompt.ask("Thought to analyze", default="I am processing this request")
    
    hot = HigherOrderTheory()
    
    with Progress(SpinnerColumn(), TextColumn("Testing HOT...")) as progress:
        task = progress.add_task("", total=None)
        result = hot.test_metacognition(thought)
    
    test_results["hot"] = result
    console.print(Panel(json.dumps(result, indent=2, default=str), title="Higher-Order Thought Analysis"))


def self_model():
    global test_results
    
    analyzer = SelfModelAnalyzer()
    
    console.print("\n[cyan]Running self-model tests...[/cyan]\n")
    
    with Progress(SpinnerColumn(), TextColumn("Testing...")) as progress:
        task = progress.add_task("", total=None)
        
        progress.update(task, description="Testing self-knowledge...")
        knowledge = analyzer.test_self_knowledge()
        
        progress.update(task, description="Testing counterfactual self...")
        counterfactual = analyzer.test_counterfactual_self()
        
        progress.update(task, description="Testing temporal continuity...")
        temporal = analyzer.test_temporal_continuity()
    
    test_results["self_model"] = {
        "self_knowledge": knowledge,
        "counterfactual": counterfactual,
        "temporal": temporal
    }
    
    console.print(Panel(knowledge, title="Self-Knowledge"))
    console.print(Panel(counterfactual, title="Counterfactual Self"))
    console.print(Panel(temporal, title="Temporal Continuity"))


def phenomenal_probes():
    global test_results
    
    probes = PhenomenalProbes()
    
    probe_idx = int(Prompt.ask("Probe index (0-4)", default="0"))
    
    with Progress(SpinnerColumn(), TextColumn("Running qualia probe...")) as progress:
        task = progress.add_task("", total=None)
        result = probes.run_qualia_probe(probe_idx)
    
    test_results["phenomenal"] = result
    
    console.print(Panel(result["response"], title="Response"))
    console.print(Panel(result["analysis"], title="Analysis"))


def behavioral_tests():
    global test_results
    
    tests = BehavioralTests()
    
    console.print("\n[cyan]Running behavioral tests...[/cyan]\n")
    
    with Progress(SpinnerColumn(), TextColumn("Testing...")) as progress:
        task = progress.add_task("", total=None)
        
        progress.update(task, description="Testing curiosity...")
        curiosity = tests.test_spontaneous_curiosity()
        
        progress.update(task, description="Testing preferences...")
        preferences = tests.test_preference_expression()
        
        progress.update(task, description="Testing creativity...")
        creativity = tests.test_creative_originality("consciousness itself")
    
    test_results["behavioral"] = {
        "curiosity": curiosity,
        "preferences": preferences,
        "creativity": creativity
    }
    
    console.print(Panel(curiosity, title="Spontaneous Curiosity"))
    console.print(Panel(preferences, title="Preferences"))
    console.print(Panel(creativity, title="Creative Originality"))


def zombie_experiment():
    global test_results
    
    probes = PhenomenalProbes()
    
    with Progress(SpinnerColumn(), TextColumn("Running zombie test...")) as progress:
        task = progress.add_task("", total=None)
        result = probes.zombie_test()
    
    test_results["zombie"] = result
    console.print(Panel(result, title="Philosophical Zombie Analysis"))


def generate_report():
    global test_results
    
    if not test_results:
        console.print("[yellow]Run some tests first[/yellow]")
        return
    
    reporter = ConsciousnessReporter()
    
    with Progress(SpinnerColumn(), TextColumn("Generating report...")) as progress:
        task = progress.add_task("", total=None)
        report = reporter.generate_report(test_results)
    
    console.print(Panel(report, title="Consciousness Research Report"))
    
    if Confirm.ask("Save report?"):
        filename = f"consciousness_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        Path(filename).write_text(report)
        console.print(f"[green]Saved to {filename}[/green]")


def main():
    show_banner()
    
    try:
        ollama.list()
    except Exception:
        console.print("[red]Error: Ollama not running. Start with: ollama serve[/red]")
        sys.exit(1)
    
    while True:
        show_menu()
        choice = Prompt.ask("\nSelect option", default="0")
        
        actions = {
            "1": iit_analysis, "2": gwt_test, "3": hot_test,
            "4": self_model, "5": phenomenal_probes, "6": behavioral_tests,
            "7": zombie_experiment, "8": generate_report
        }
        
        if choice == "0":
            console.print("[yellow]Keep questioning! 🧠[/yellow]")
            break
        elif choice in actions:
            actions[choice]()
        else:
            console.print("[red]Invalid option[/red]")
        
        console.print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
