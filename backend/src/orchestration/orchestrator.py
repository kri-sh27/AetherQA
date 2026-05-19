import asyncio
from typing import Dict, Any
from datetime import datetime
from loguru import logger

from ..agents.url_discovery_agent.agent import URLDiscoveryAgent
from ..agents.scope_identification_agent.agent import ScopeIdentificationAgent
from ..agents.ui_crawler_agent.agent import UICrawlerAgent
from ..agents.form_validation_agent.agent import FormValidationAgent
from ..agents.hidden_element_agent.agent import HiddenElementAgent
from ..agents.button_logic_agent.agent import ButtonLogicAgent
from ..agents.network_agent.agent import NetworkAgent
from ..agents.browser_compat_agent.agent import BrowserCompatAgent
from ..agents.test_blueprint_agent.agent import TestBlueprintAgent
from ..agents.code_generation_agent.agent import CodeGenerationAgent
from ..models.analysis import AnalysisDB, AnalysisStatus

class AnalysisOrchestrator:
    """Orchestrates multi-agent analysis pipeline"""
    
    def __init__(self):
        self.agents = {
            'url_discovery': URLDiscoveryAgent(),
            'scope_identification': ScopeIdentificationAgent(),
            'ui_crawler': UICrawlerAgent(),
            'form_validation': FormValidationAgent(),
            'hidden_elements': HiddenElementAgent(),
            'button_logic': ButtonLogicAgent(),
            'network': NetworkAgent(),
            'browser_compat': BrowserCompatAgent(),
            'blueprint': TestBlueprintAgent(),
            'code_generation': CodeGenerationAgent()
        }
        
    async def run_analysis(
        self,
        analysis_id: str,
        target_url: str,
        options: Dict[str, Any]
    ):
        """Execute full analysis pipeline"""
        try:
            # Update status to running
            await AnalysisDB.update_status(analysis_id, AnalysisStatus.RUNNING)
            
            # Phase 1: Discovery & Scope
            await self._update_progress(analysis_id, "Discovering URLs", 5)
            discovered_urls = await self.agents['url_discovery'].analyze(target_url)
            
            await self._update_progress(analysis_id, "Identifying scope", 10)
            scope = await self.agents['scope_identification'].analyze(
                target_url, discovered_urls
            )
            
            # Phase 2: Deep UI Analysis
            await self._update_progress(analysis_id, "Crawling UI", 20)
            ui_structure = await self.agents['ui_crawler'].crawl(
                target_url, scope['critical_paths']
            )
            
            # Parallel analysis of UI components
            await self._update_progress(analysis_id, "Analyzing forms", 35)
            form_tasks = [
                self.agents['form_validation'].analyze(ui_structure['forms']),
                self.agents['hidden_elements'].detect(ui_structure['components']),
                self.agents['button_logic'].analyze(ui_structure['interactions']),
                self.agents['network'].intercept(target_url, ui_structure['api_calls'])
            ]
            form_results, hidden_results, button_results, network_results = await asyncio.gather(*form_tasks)
            
            # Phase 3: Compatibility Testing
            await self._update_progress(analysis_id, "Testing browser compatibility", 60)
            compat_results = await self.agents['browser_compat'].test(
                target_url,
                options.get('browsers', ['chromium', 'firefox', 'webkit'])
            )
            
            # Phase 4: Test Blueprint Generation
            await self._update_progress(analysis_id, "Generating test blueprint", 75)
            blueprint = await self.agents['blueprint'].generate(
                url=target_url,
                scope=scope,
                ui_structure=ui_structure,
                form_validation=form_results,
                hidden_elements=hidden_results,
                button_logic=button_results,
                network_behavior=network_results,
                compatibility=compat_results
            )
            
            # Store blueprint
            await AnalysisDB.save_blueprint(analysis_id, blueprint)
            
            # Phase 5: Code Generation
            await self._update_progress(analysis_id, "Generating test code", 90)
            test_code = await self.agents['code_generation'].generate(
                blueprint,
                frameworks=['playwright', 'selenium', 'api']
            )
            
            # Store generated tests
            await AnalysisDB.save_test_code(analysis_id, test_code)
            
            # Complete
            await AnalysisDB.update_status(analysis_id, AnalysisStatus.COMPLETED, 100)
            logger.info(f"Analysis {analysis_id} completed successfully")
            
        except Exception as e:
            logger.error(f"Analysis {analysis_id} failed: {str(e)}")
            await AnalysisDB.update_status(
                analysis_id,
                AnalysisStatus.FAILED,
                error=str(e)
            )
            raise
            
    async def _update_progress(self, analysis_id: str, message: str, percentage: int):
        """Update progress via WebSocket"""
        await AnalysisDB.update_progress(analysis_id, percentage, message)
        # Also push via WebSocket for real-time UI updates
        await self._send_websocket_update(analysis_id, {
            'type': 'progress',
            'percentage': percentage,
            'message': message
        })