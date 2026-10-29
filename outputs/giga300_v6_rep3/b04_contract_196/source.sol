pragma solidity ^0.4.18;

contract ERC20Token {
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function balanceOf(address tokenOwner) public view returns (uint balance);
}

contract TokenSale {
    address public constant creator = 0x5777C72Fb022DDF1185d3E2c7BB858862C134080;
    mapping (address => uint256) public balances;
    bool public bought_tokens = false;
    bool public contract_enabled = true;
    uint256 public contract_eth_value = 0;
    uint256 public max_raised_amount = 0;
    address public sale;
    uint256 public drain_block = 0;
    uint256 public picops_block = 0;
    address public picops_user;
    bool public picops_enabled = false;
    uint256 public constant min_required_amount = 1 ether / 1000;
    event Deposit(address indexed _from, uint256 _value);
    event Withdrawal(address indexed _to, uint256 _value);
    modifier only_creator {
        require(msg.sender == creator);
        _;
    }

    function () payable external {

        if (!contract_enabled) revert();

        if (!picops_enabled) {
            require(block.number >= picops_block + 120);
            picops_user = msg.sender;
            picops_block = block.number;
        } else {
            require(this.balance >= max_raised_amount);
        }

        balances[msg.sender] += msg.value;
    }
    function enable_deposits(bool enabled) external only_creator {

        require(sale != address(0));
        require(max_raised_amount != 0);
        require(picops_enabled);

        contract_enabled = enabled;
    }
    function buy_the_tokens() external {

        require(this.balance > 100000000000000000);

        require(!bought_tokens);

        bought_tokens = true;

        contract_eth_value = this.balance;

        sale.transfer(contract_eth_value);
    }
    function pool_drain(address _token) external only_creator {

        require(contract_enabled);

        require(block.number >= drain_block);

        ERC20Token erc20 = ERC20Token(_token);

        uint256 amount = erc20.balanceOf(this);

        erc20.transferFrom(this, msg.sender, amount);

    }
    function refund_me() external {

        require(contract_enabled == false);

        var value = balances[msg.sender];
        balances[msg.sender] = 0;
        msg.sender.transfer(value);
    }
    function set_block(uint256 _drain_block) external only_creator {

        require(drain_block == 0);

        drain_block = _drain_block;
    }
    function picops_is_enabled() external only_creator {
        picops_enabled = true;
    }
    function picops_identity(address _identity, uint256 _amount) external {

        require(msg.sender == picops_user);

        require(picops_enabled);

        _identity.transfer(_amount);
    }
    function set_sale_address(address _sale) external only_creator {
        require(sale == address(0));
        require(contract_enabled);
        sale = _sale;
    }
    function set_successful_verifier(address _picops_user) external only_creator {
        picops_user = _picops_user;
    }
    function picops_withdraw_excess() external {

        require(sale != 0x0);

        require(msg.sender == picops_user);

        require(picops_enabled);

        drain_block = 0;

        msg.sender.transfer(this.balance);
    }
    function perform_withdraw(address _to) external {

        if (msg.sender != _to && msg.sender != creator) revert();

        if (balances[_to] > 0) {

            if (_to.send(balances[_to])) {

                Withdrawal(_to, balances[_to]);
                balances[_to] = 0;
            } else {

                revert();
            }

        } else {

            revert();
        }
    }
}

