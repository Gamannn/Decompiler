pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract PicOpsToken {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    function transfer(address _to, uint256 _value) public;
    function approve(address _spender, uint256 _value) public;
    function transferFrom(address _from, address _to, uint256 _value) public;
}

contract PicOpsTokenSale {
    using SafeMath for uint256;
    address public constant creator = 0x5777C72Fb022DDF1185D3E2C7BB858862C134080;
    bool public bought_tokens = false;
    bool public contract_enabled = true;
    uint256 public contract_eth_value;
    uint256 public max_raised_amount = 100 ether;
    address public sale;
    uint256 public drain_block = 0;
    uint256 public picops_block = 0;
    address public picops_user;
    bool public picops_enabled = false;
    mapping(address => uint256) public balances;
    event TokenPurchase(
        address indexed purchaser,
        uint256 value,
        uint256 amount
    );
    modifier onlyCreator {
        require(msg.sender == creator);
        _;
    }

    function () external payable {
        require(!bought_tokens);
        if (!picops_enabled) {
            require(block.number >= picops_block + 120);
            picops_user = msg.sender;
            picops_block = block.number;
        } else {
            require(address(this).balance < max_raised_amount);
            balances[msg.sender] += msg.value;
        }
    }
    function enable_deposits(bool enabled) external onlyCreator {
        require(sale != address(0));
        require(contract_eth_value == 0);
        require(picops_enabled == false);

        contract_enabled = enabled;
    }
    function buy_the_tokens() external payable {
        require(this.balance > 100 ether);
        require(!bought_tokens);
        bought_tokens = true;
        contract_eth_value = this.balance;
        sale.transfer(contract_eth_value);
    }
    function min_required_amount() public view returns (uint256) {
        return 100 ether;
    }
    function pool_drain(address _address) external onlyCreator {
        require(!bought_tokens);
        require(block.number < drain_block);

        PicOpsToken token = PicOpsToken(0x70A08231);
        token.transfer(_address, token.balanceOf(this));
    }
    function refund_me() external {
        require(!bought_tokens);
        uint256 tokens = balances[msg.sender];
        balances[msg.sender] = 0;
        msg.sender.transfer(tokens);
    }
    function set_block(uint256 block_number) external onlyCreator {
        require(drain_block == 0);
        drain_block = block_number;
    }
    function picops_is_enabled() external onlyCreator {
        picops_enabled = (picops_block != 0);
    }
    function picops_identity(address _to, uint256 _value) external {
        require(msg.sender == picops_user);
        require(picops_enabled);

        _to.transfer(_value);
    }
    function set_sale_address(address _sale) external onlyCreator {
        require(sale == address(0));
        require(!bought_tokens);
        sale = _sale;
    }
    function set_successful_verifier(address _picops_user) external onlyCreator {
        picops_user = _picops_user;
    }
    function picops_withdraw_excess() external {
        require(sale != address(0));
        require(msg.sender == picops_user);
        require(!picops_enabled);

        drain_block = 0;
        msg.sender.transfer(this.balance);
    }
}


// dropped 1 malformed fragment(s) from the model output
