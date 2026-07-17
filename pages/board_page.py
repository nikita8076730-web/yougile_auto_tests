from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


class BoardPage(BasePage):
    # Locators
    ADD_TASK_ICON = (By.CSS_SELECTOR, 'svg[type="ui"] path[d*="M12 5l0 14"]')
    TASK_NAME_INPUT = (By.CSS_SELECTOR, 'textarea[data-testid="board-task-input-name"]')
    ADD_TASK_BUTTON = (By.XPATH, '//span[contains(text(), "Добавить задачу")]')
    COMMENT_EDITOR = (By.CSS_SELECTOR, 'div#chat-item-editor')
    COMMENT_INPUT = (By.CSS_SELECTOR, 'div#chat-item-editor [contenteditable="true"]')
    SEND_COMMENT_BUTTON = (By.CSS_SELECTOR, 'div#chat-item-editor svg[type="ui"] path[d*="M21 3l-6.5 18"]')

    def click_add_task(self) -> None:
        self.click(self.ADD_TASK_ICON)

    def enter_task_name(self, name: str) -> None:
        self.send_keys(self.TASK_NAME_INPUT, name)

    def create_task(self, name: str) -> None:
        self.click_add_task()
        self.enter_task_name(name)
        self.click(self.ADD_TASK_BUTTON)

    def is_task_present(self, name: str) -> bool:
        try:
            task_locator = (By.XPATH, f'//div[contains(text(), "{name}")]')
            self.find_element(task_locator)
            return True
        except:
            return False

    def open_task(self, name: str) -> None:
        task_locator = (By.XPATH, f'//div[contains(text(), "{name}")]')
        self.click(task_locator)

    def add_comment(self, text: str) -> None:
        self.click(self.COMMENT_EDITOR)
        self.send_keys(self.COMMENT_INPUT, text)
        self.click(self.SEND_COMMENT_BUTTON)

    def is_comment_present(self, text: str) -> bool:
        try:
            comment_locator = (By.XPATH, f'//div[contains(text(), "{text}")]')
            self.find_element(comment_locator)
            return True
        except:
            return False

    def drag_and_drop_task(self, task_name: str, column_index: int) -> None:
        task = self.find_element((By.XPATH, f'//div[contains(text(), "{task_name}")]'))
        column = self.find_element((By.CSS_SELECTOR, f'.column:nth-child({column_index})'))
        actions = ActionChains(self.driver)
        actions.drag_and_drop(task, column).perform()

    def get_task_column(self, task_name: str) -> str:
        task = self.find_element((By.XPATH, f'//div[contains(text(), "{task_name}")]'))
        parent = task.find_element(By.XPATH, './ancestor::div[contains(@class, "column")]')
        return parent.get_attribute('data-column-id')
