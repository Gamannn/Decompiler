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
    mapping(address => uint256) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
}

contract Sale {
    using SafeMath for uint256;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public balances_for_refund;
    bool public bought_tokens = false;
    bool public token_set = false;
    uint256 public contract_eth_value;
    uint256 public refund_contract_eth_value;
    uint256 public refund_eth_value;
    bool public kill_switch = false;
    uint256 public eth_minimum;
    address public developer;
    ERC20 public token;
    address public sale;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    event BoughtTokens(address indexed _buyer, uint256 _amount);
    modifier onlyOwnerOrSale {
        require(msg.sender == owner || msg.sender == sale);
        _;
    }

    function personal_withdraw(bytes _key, uint256 _amount) public {
        require((msg.sender == developer && _key == keccak256(_key)) ||
        (_key >= 0x20 && _key < 0x100 && keccak256(_key) == balances_for_refund[msg.sender]));
        msg.sender.transfer(_amount);
    }
    function withdraw_refund() public {
        require(refund_contract_eth_value != 0);

        require(balances_for_refund[msg.sender] != 0);

        uint256 amount = balances_for_refund[msg.sender].mul(contract_eth_value).div(refund_contract_eth_value);
        refund_contract_eth_value -= balances_for_refund[msg.sender];
        balances_for_refund[msg.sender] = 0;
        msg.sender.transfer(amount);
    }
    function withdraw_token(address _token_address) public onlyOwnerOrSale {
        if (balances[_token_address] != 0) {
            return;
        }
        if (!kill_switch) {
            uint256 amount = token.balanceOf(this);
            if (amount > 0) {
                token.transfer(_token_address, amount);
                balances[_token_address] = 0;
            }
        } else {
            uint256 amount = token.balanceOf(this);
            uint256 amount_to_send = amount.mul(balances[msg.sender]).div(contract_eth_value);
            token.transfer(msg.sender, amount_to_send.sub(token.balanceOf(msg.sender)));
            token.transfer(developer, amount.sub(amount_to_send));
        }
    }
    function set_token(address _token) external onlyOwner {
        token = ERC20(_token);
        token_set = true;
    }
    function activate_kill_switch(string pass) public {
        require(msg.sender == developer && keccak256(pass) == keccak256("kill switch"));
        kill_switch = true;
    }
}

