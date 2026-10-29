pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20 is Ownable {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
}

contract Sale {
    using SafeMath for uint256;
    mapping(address => uint256) public balances;
    uint256 public buy_bounty = 0.001 ether;
    uint256 public withdraw_bounty = 0.001 ether;
    bool public bought_tokens = false;
    uint256 public contract_eth_value;
    bool public kill_switch = false;
    uint256 public earliest_buy_time;
    uint256 public eth_cap = 100 ether;
    address public developer;
    ERC20 public sale;
    address public token;
    event LogBuyBountyAdded(address indexed sender, uint256 amount);
    event LogWithdrawBountyAdded(address indexed sender, uint256 amount);
    event LogSaleActivated();
    event LogTokensBought(address indexed buyer, uint256 tokens);
    event LogClaimedBounty(address indexed claimer, uint256 amount);
    modifier onlyDeveloperOrTokenContract {
        require(msg.sender == developer || msg.sender == address(sale));
        _;
    }

    function claim_bounty() external {
        if (bought_tokens) {
            return;
        } else if (now < earliest_buy_time) {
            return;
        } else if (!kill_switch) {
            return;
        } else if (token == address(0)) {
            revert();
        } else {
            bought_tokens = true;
            buy_bounty = 0;
            withdraw_bounty = 0;
            contract_eth_value = this.balance.sub(buy_bounty).sub(withdraw_bounty);
            sale.transfer(token, contract_eth_value);
            msg.sender.transfer(contract_eth_value);
        }
    }
    function add_to_withdraw_bounty() external payable onlyDeveloperOrTokenContract {
        withdraw_bounty += msg.value;
    }
    function set_addresses(address _token, address _sale) external {
        require(msg.sender == developer);
        require(sale == address(0));
        token = _token;
        sale = ERC20(_sale);
    }
    function withdraw(address beneficiary) external {
        require(!bought_tokens && now > earliest_buy_time + 1 years);

        if (balances[beneficiary] == 0) {
            return;
        }

        if (!bought_tokens) {
            uint256 value = balances[beneficiary];
            balances[beneficiary] = 0;
            beneficiary.transfer(value);
            contract_eth_value -= value;
        } else {
            uint256 value = balances[beneficiary];
            uint256 fee = value / 100;
            uint256 tokens = value - fee;
            balances[beneficiary] = 0;
            sale.transfer(token, value);
            sale.transfer(developer, fee);
        }
    }
    function add_to_buy_bounty() payable external {
        require(msg.sender == developer);
        buy_bounty += msg.value;
    }
    function activate_kill_switch(string password) external payable onlyDeveloperOrTokenContract {
        buy_bounty = 0;
        kill_switch = true;
        developer.transfer(contract_eth_value);
    }
}

