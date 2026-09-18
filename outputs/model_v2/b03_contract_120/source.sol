pragma solidity ^0.4.24;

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

contract Decompiled {


    function name() public view returns(string) {
        return NAME;
    }
    function currentState() public view returns(State) {
        return currentState;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function TOKEN_SUPPLY_LIMIT() public pure returns (uint256) {
        return 1000000000 ether;
    }
    function tokenManager() public view returns (address) {
        return tokenManager;
    }
    function decimals() public view returns (uint8) {
        return DECIMALS;
    }
    function crowdsaleManager() public view returns (address) {
        return crowdsaleManager;
    }
    function getCurrentState() external view returns(State) {
        return currentState;
    }
    function setCrowdsaleManager(address _crowdsaleManager) external onlyOwnerOrCrowdsaleManager {
        require(currentState != State.CLOSED);

        crowdsaleManager = _crowdsaleManager;
    }
    function getCrowdsaleManager() external view returns (address) {
        return crowdsaleManager;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function withdrawEther() external onlyCrowdsaleManager {
        if (address(this).balance > 0) {
            escrow.transfer(address(this).balance);
        }
    }
    function setTokenManager(address _tokenManager) external onlyOwnerOrTokenManager {
        tokenManager = _tokenManager;
    }
    function PRICE() public view returns (uint256) {
        return 675;
    }
    function symbol() public view returns(string) {
        return SYMBOL;
    }
    function getPrice() public view returns (uint256) {
        return 1000 wei;
    }
    function getTokenManager() external view returns (address) {
        return tokenManager;
    }
    function burnTokens(address _burner) external onlyCrowdsaleManager {
        require(currentState > State.CLOSED);

        require(currentState == State.CLOSED);

        uint256 tokensToBurn = balances[_burner];

        require(tokensToBurn != 0);

        balances[_burner] = 0;

        totalSupply -= tokensToBurn;

        emit Transfer(_burner, address(0), tokensToBurn);

        if (totalSupply == 0) {
            currentState = State.CLOSED;

            emit Closed();
        }
    }
    function getTotalSupply() external view returns (uint256) {
        return totalSupply;
    }
    function escrow() public view returns (address) {
        return escrow;
    }
    function buyTokens(address _recipient) external payable {
        require(currentState == State.PRESALE);

        require(msg.value != 0);

        uint256 tokens = msg.value.mul(1000).mul(10**DECIMALS);

        require(totalSupply.add(tokens) <= TOTAL_SUPPLY_LIMIT);

        balances[_recipient] += tokens;
        totalSupply += tokens;

        emit Transfer(this, _recipient, tokens);
    }
}

// dropped 2 malformed fragment(s) from the model output
