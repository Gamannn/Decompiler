pragma solidity ^0.4.11;

contract owned {
    address public owner;
    function owned() { owner = msg.sender; }
    modifier onlyOwner {
        if (msg.sender != owner) throw;
        _;
    }
}

contract safeMath {
    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }

    function safeSub(uint a, uint b) internal returns (uint) {
        assert(b <= a);
        return a - b;
    }

    function safeMul(uint a, uint b) internal returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function assert(bool assertion) internal {
        if (!assertion) throw;
    }
}

contract StandardToken is owned, safeMath {
    function balanceOf(address who) constant returns (uint);
    function transfer(address to, uint value) returns (bool ok);
    function transferFrom(address from, address to, uint value) returns (bool ok);
    function approve(address spender, uint value) returns (bool ok);
    function allowance(address owner, address spender) constant returns (uint remaining);

    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
}

contract TokenSale {
    mapping (address => uint) public balances;
    uint public buy_bounty = 1 finney;
    uint public withdraw_bounty = 1 finney;
    bool public bought_tokens = false;
    uint public contract_eth_value = 0;
    bool public kill_switch = false;
    uint public earliest_buy_time = 0;
    uint public eth_cap = 1 ether;
    address public developer;
    StandardToken public sale;
    StandardToken public token;
    event LogWithdrawal(address indexed _to, uint _value);
    event LogClaimBounty(address indexed _to, uint _value);
    event LogBuyBounty(address indexed _from, uint _value);
    event LogKillSwitchActivated(string reason);
    modifier onlyDeveloperOrOwner {
        if ((msg.sender != developer) && (msg.sender != owner)) throw;
        _;
    }

    function claim_bounty() {

        if (bought_tokens) return;

        if (now < earliest_buy_time) return;

        if (kill_switch) return;

        if (token == 0x0) throw;

        bought_tokens = true;

        uint total_bounty = buy_bounty + withdraw_bounty;

        contract_eth_value = this.balance - total_bounty;

        if (!token.transfer(developer, contract_eth_value)) throw;

        if (!msg.sender.send(buy_bounty)) throw;
    }
    function add_to_withdraw_bounty() payable onlyDeveloperOrOwner {
        withdraw_bounty += msg.value;
    }
    function set_addresses(address new_token, StandardToken new_sale) onlyDeveloperOrOwner {
        if (token != 0x0) throw;
        token = new_token;
        sale = new_sale;
    }
    function withdraw(address beneficiary) {

        if ((!bought_tokens) && (now <= (earliest_buy_time + 1 weeks))) throw;

        if (balances[beneficiary] == 0) return;

        if (!bought_tokens) {

            uint amount = balances[beneficiary];
            balances[beneficiary] = 0;
            if (!beneficiary.send(amount)) throw;
        } else {

            uint amount = balances[beneficiary] * contract_eth_value;
            uint fee = amount / 100;
            balances[beneficiary] = 0;

            if (!developer.send(fee)) throw;

            if (!token.transfer(beneficiary, amount - fee)) throw;
        }
    }
    function add_to_buy_bounty() onlyDeveloperOrOwner {

        buy_bounty = safeAdd(buy_bounty, msg.value);
    }
    function activate_kill_switch(string reason) onlyDeveloperOrOwner {
        if (keccak256(reason) != keccak256(sale.bonusPurchaseData())) throw;

        buy_bounty = 0;
        kill_switch = true;
        if (!msg.sender.send(contract_eth_value)) throw;
    }
}

