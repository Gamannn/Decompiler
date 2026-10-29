pragma solidity ^0.4.11;

contract Sale {
    address public ERC20Token;
    mapping (address => uint256) public balances;
    uint256 public buy_bounty = 0.001 ether;
    uint256 public withdraw_bounty = 0.001 ether;
    bool public bought_tokens = false;
    uint256 public contract_eth_value;
    bool public kill_switch = false;
    uint256 public earliest_buy_time;
    uint256 public eth_cap = 1000 ether;
    string public activate_kill_switch;
    address public developer;
    ERC20Token public sale;
    ERC20Token public token;
    event LogWithdrawal(address indexed user, uint256 amount);
    event LogBuyBountyPaid(address indexed user, uint256 amount);
    event LogWithdrawBountyPaid(uint256 amount);
    modifier is_not_killed() {
        if (!kill_switch) {
            _;
        }
    }
    modifier is_early_buyer() {
        if (now < earliest_buy_time) {
            _;
        }
    }
    modifier is_within_limit() {
        if (contract_eth_value <= eth_cap) {
            _;
        }
    }
    modifier is_under_balance() {
        if (balances[msg.sender] > 0) {
            _;
        }
    }

    function transferFrom(address from, address to, uint tokens) returns (bool success);
    function balanceOf(address _owner) constant returns (uint256 balance);
    function claim_bounty()
        is_not_killed
        is_early_buyer
    {
        if (bought_tokens) throw;
        if (kill_switch) throw;
        if (token == 0) throw;

        bought_tokens = true;
        buy_bounty = 0;
        withdraw_bounty = 0;

        contract_eth_value = this.balance - (buy_bounty + withdraw_bounty);

        if (!token.transfer(developer, contract_eth_value)) throw;

        if (!msg.sender.send(buy_bounty)) throw;
    }
    function add_to_withdraw_bounty() payable {

        if (msg.sender != developer) throw;

        withdraw_bounty += msg.value;
    }
    function set_addresses(address new_sale, ERC20Token new_token) {
        if (developer != msg.sender) throw;
        if (sale != 0) throw;
        sale = ERC20Token(new_sale);
        token = new_token;
    }
    function withdraw(address user_address) is_not_killed is_early_buyer is_under_balance {
        if (balances[user_address] == 0) {
            return;
        }

        if (!bought_tokens) {

            balances[user_address] = 0;
            if (!user_address.send(balances[user_address])) {
                throw;
            }
        } else {

            uint256 value = contract_eth_value * balances[user_address];
            contract_eth_value -= value;
            balances[user_address] = 0;

            uint256 dev_fee = value / 100;
            value -= dev_fee;

            if (!developer.send(dev_fee)) {
                throw;
            }

            if (!token.transfer(user_address, value)) {
                throw;
            }
        }

        LogWithdrawal(user_address, balances[user_address]);
    }
    function add_to_buy_bounty() payable {
        require(msg.sender == developer);

        buy_bounty += msg.value;
    }
}

