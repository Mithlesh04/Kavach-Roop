# recipes/chat-view

A chat: a list of messages, a field named `Message` and a Send button in a flex row; Enter in the field also sends. The list is a list of records in state, so a sent message joins it with `+`. API [1.2](../../../docs/api/01-elements.md#12-text), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [5.2](../../../docs/api/05-events-and-input.md#52-the-order-events-go-in), [5.3](../../../docs/api/05-events-and-input.md#53-form-controls).

Each text dump is taken after a send, when the field is empty again. The text dump is `innerText`, so each message's `p` has a blank line around it.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-send-with-enter](recipes-send-with-enter.kav) | recipes | positive | Enter sends; the field empties |
| [recipes-send-twice-keeps-order](recipes-send-twice-keeps-order.kav) | recipes | positive | two sends, newest at the bottom |
| [recipes-empty-message-not-sent](recipes-empty-message-not-sent.kav) | recipes | positive | an empty field sends nothing |
| [recipes-message-text-is-not-markup](recipes-message-text-is-not-markup.kav) | recipes | positive | `<b>hi</b>` is shown as typed |
| [recipes-scroll-to-newest-message](recipes-scroll-to-newest-message.kav) | recipes | positive | `form(on_submit:)` sends on Enter; an effect scrolls the newest message into view |
