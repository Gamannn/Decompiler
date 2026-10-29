pragma solidity ^0.4.11;

contract ProxyToken {
    function proxyPayment(address participant) payable returns (bool success);

    function issueTokens(address beneficiary, uint256 amount) returns (bool success);
}

contract TokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData); }

contract ePxroxy {
    address public owner;
    address public issuingTokenOwner;
    string public constant name = "ePxroy";
    string public constant symbol = "ePxroxy";
    uint8 public constant decimals = 8;
    uint256 public constant totalSupply = 100000000 * 1 ether;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    bool public transfersEnabled = true;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value)
        returns (bool success) {

        if (!transfersEnabled) throw;

        if (_value != 0 && allowance[msg.sender][_spender] != 0) throw;

        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function swapProxyTokens() {

        ProxyToken proxyTokenContract = ProxyToken(issuingTokenOwner);

        uint256 tokensToSwap = balanceOf[msg.sender];

        require(tokensToSwap > 0);

        if(proxyTokenContract.issueTokens(this, tokensToSwap)){

            proxyTokenContract.proxyPayment.value(tokensToSwap * 100)(msg.sender);

            require(balanceOf[issuingTokenOwner] == 0);

            transfer(issuingTokenOwner, tokensToSwap * 100);

            Transfer(msg.sender, issuingTokenOwner, tokensToSwap);
        }

    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        if (msg.sender != owner) {
            if (!transfersEnabled) throw;
            allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);
        }

        return super.transferFrom(_from, _to, _value);
    }
    function safeSub(uint256 a, uint256 b) internal returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function allowed(address _owner, address _spender) constant returns (uint remaining) {
        return allowance[_owner][_spender];
    }
    function changeOwner(address newOwner) onlyOwner {
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        if (msg.sender != owner && !transfersEnabled) throw;
        return super.transfer(_to, _value);
    }
    function claimTokens(address tokenAddress) onlyOwner {
        if (tokenAddress == 0) {
            owner.transfer(this.balance);
            return;
        }
        TokenERC20 token = TokenERC20(tokenAddress);
        uint256 amount = token.balanceOf(this);
        token.transfer(owner, amount);
        Transfer(tokenAddress, owner, amount);
    }
    function enableTransfers(bool enabled) onlyOwner {
        transfersEnabled = enabled;
    }
}

